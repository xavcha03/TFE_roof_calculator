import os
import cv2
import yt_dlp
import tempfile
import hashlib
from pathlib import Path
from typing import Optional, Dict, Tuple
import json
from datetime import datetime
import re


class VideoProcessor:
    def __init__(self, videos_dir: str = None):
        """Initialise le processeur vidéo avec un répertoire de sauvegarde permanent."""
        if videos_dir is None:
            # Utiliser un dossier permanent dans le projet
            self.videos_dir = Path(__file__).parent.parent / "videos"
        else:
            self.videos_dir = Path(videos_dir)
        self.videos_dir.mkdir(parents=True, exist_ok=True)
        self.video_cache: Dict[str, Dict] = {}
    
    def _get_video_id(self, url: str) -> str:
        """Génère un ID unique pour la vidéo à partir de l'URL."""
        return hashlib.md5(url.encode()).hexdigest()
    
    def _get_video_filename(self, video_id: str, title: str = None) -> str:
        """Génère un nom de fichier lisible pour la vidéo."""
        if title:
            # Nettoyer le titre pour le nom de fichier
            clean_title = re.sub(r'[<>:"/\\|?*]', '_', title)
            clean_title = re.sub(r'\s+', '_', clean_title)
            clean_title = clean_title[:100]  # Limiter la longueur
            return f"{video_id}_{clean_title}.mp4"
        return f"{video_id}.mp4"
    
    def _get_video_path(self, video_id: str, title: str = None) -> Path:
        """Retourne le chemin du fichier vidéo."""
        filename = self._get_video_filename(video_id, title)
        return self.videos_dir / filename
    
    def _get_info_path(self, video_id: str) -> Path:
        """Retourne le chemin du fichier d'information."""
        return self.videos_dir / f"{video_id}_info.json"
    
    def _find_existing_video(self, video_id: str) -> Optional[Path]:
        """Cherche une vidéo existante par son ID."""
        # Chercher tous les fichiers mp4 qui commencent par le video_id
        pattern = f"{video_id}_*.mp4"
        matches = list(self.videos_dir.glob(pattern))
        if matches:
            return matches[0]
        # Chercher aussi le format simple
        simple_path = self.videos_dir / f"{video_id}.mp4"
        if simple_path.exists():
            return simple_path
        return None
    
    def download_video(self, url: str) -> Tuple[str, Dict]:
        """
        Télécharge une vidéo YouTube et retourne son ID et ses informations.
        Si la vidéo existe déjà, elle n'est pas re-téléchargée.
        
        Returns:
            Tuple[str, Dict]: (video_id, info_dict)
        """
        video_id = self._get_video_id(url)
        info_path = self._get_info_path(video_id)
        
        # Vérifier d'abord si on a déjà les infos
        if info_path.exists():
            with open(info_path, 'r') as f:
                info = json.load(f)
            title = info.get('title', 'Unknown')
            video_path = self._get_video_path(video_id, title)
            
            # Si la vidéo existe déjà avec ce nom, retourner les infos
            if video_path.exists():
                return video_id, info
            
            # Sinon, chercher une vidéo existante avec ce video_id
            existing_video = self._find_existing_video(video_id)
            if existing_video:
                return video_id, info
        
        # Récupérer d'abord les infos sans télécharger pour obtenir le titre
        ydl_opts_info = {
            'quiet': True,
            'no_warnings': True,
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts_info) as ydl:
                # Extraire les infos sans télécharger
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'Unknown')
                
                # Vérifier si une vidéo avec ce video_id existe déjà
                existing_video = self._find_existing_video(video_id)
                if existing_video:
                    # La vidéo existe déjà, juste sauvegarder/mettre à jour les infos
                    video_info = {
                        'title': title,
                        'duration': info.get('duration', 0),
                        'fps': info.get('fps', 30),
                        'width': info.get('width', 0),
                        'height': info.get('height', 0),
                    }
                    with open(info_path, 'w') as f:
                        json.dump(video_info, f)
                    return video_id, video_info
                
                # Sinon, préparer le chemin pour le nouveau téléchargement
                video_path = self._get_video_path(video_id, title)
                
                # Sinon, télécharger la vidéo
                ydl_opts = {
                    'format': 'bestvideo+bestaudio/best',
                    'merge_output_format': 'mp4',
                    'outtmpl': str(video_path.with_suffix('')),
                    'quiet': True,
                    'no_warnings': True,
                }
                
                with yt_dlp.YoutubeDL(ydl_opts) as ydl_download:
                    # Télécharger la vidéo
                    info = ydl_download.extract_info(url, download=True)
                    
                    # Extraire les métadonnées importantes
                    video_info = {
                        'title': title,
                        'duration': info.get('duration', 0),
                        'fps': info.get('fps', 30),
                        'width': info.get('width', 0),
                        'height': info.get('height', 0),
                    }
                    
                    # Sauvegarder les infos
                    with open(info_path, 'w') as f:
                        json.dump(video_info, f)
                    
                    return video_id, video_info
        except Exception as e:
            raise Exception(f"Erreur lors du téléchargement: {str(e)}")
    
    def extract_frame_info(self, video_id: str) -> Dict:
        """
        Extrait les informations sur les frames d'une vidéo.
        
        Returns:
            Dict avec total_frames, fps, duration, etc.
        """
        info_path = self._get_info_path(video_id)
        
        # Chercher d'abord une vidéo existante
        existing_video = self._find_existing_video(video_id)
        if existing_video:
            video_path = existing_video
        else:
            # Charger les infos pour obtenir le titre
            if not info_path.exists():
                raise FileNotFoundError(f"Vidéo {video_id} non trouvée")
            
            with open(info_path, 'r') as f:
                info = json.load(f)
            
            title = info.get('title', 'Unknown')
            video_path = self._get_video_path(video_id, title)
        
        if not video_path.exists():
            raise FileNotFoundError(f"Vidéo {video_id} non trouvée")
        
        # Charger les infos existantes si disponibles
        if info_path.exists():
            with open(info_path, 'r') as f:
                info = json.load(f)
        else:
            info = {}
        
        # Ouvrir la vidéo pour obtenir les informations détaillées
        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            raise Exception("Impossible d'ouvrir la vidéo")
        
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS) or info.get('fps', 30)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        duration = total_frames / fps if fps > 0 else info.get('duration', 0)
        
        cap.release()
        
        # Mettre à jour les infos
        info.update({
            'total_frames': total_frames,
            'fps': fps,
            'duration': duration,
            'width': width,
            'height': height,
        })
        
        # Sauvegarder
        with open(info_path, 'w') as f:
            json.dump(info, f)
        
        return info
    
    def get_frame(self, video_id: str, frame_number: int) -> bytes:
        """
        Récupère une frame spécifique de la vidéo.
        
        Args:
            video_id: ID de la vidéo
            frame_number: Numéro de la frame (0-indexed)
        
        Returns:
            bytes: Image JPEG encodée
        """
        # Chercher la vidéo existante
        existing_video = self._find_existing_video(video_id)
        if existing_video:
            video_path = existing_video
        else:
            info_path = self._get_info_path(video_id)
            if not info_path.exists():
                raise FileNotFoundError(f"Vidéo {video_id} non trouvée")
            
            with open(info_path, 'r') as f:
                info = json.load(f)
            
            title = info.get('title', 'Unknown')
            video_path = self._get_video_path(video_id, title)
        
        if not video_path.exists():
            raise FileNotFoundError(f"Vidéo {video_id} non trouvée")
        
        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            raise Exception("Impossible d'ouvrir la vidéo")
        
        # Aller à la frame spécifiée
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()
        
        cap.release()
        
        if not ret or frame is None:
            raise Exception(f"Impossible de lire la frame {frame_number}")
        
        # Encoder en JPEG
        _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
        
        return buffer.tobytes()
    
    def save_frame_to_disk(self, video_id: str, frame_number: int, video_title: str, base_dir: str = None) -> str:
        """
        Sauvegarde une frame en JPG haute qualité dans un dossier formaté.
        
        Args:
            video_id: ID de la vidéo
            frame_number: Numéro de la frame
            video_title: Titre de la vidéo
            base_dir: Répertoire de base (par défaut: répertoire courant)
        
        Returns:
            str: Chemin du fichier sauvegardé
        """
        if base_dir is None:
            base_dir = Path.cwd()
        else:
            base_dir = Path(base_dir)
        
        # Nettoyer le titre pour le nom de fichier (enlever caractères spéciaux)
        clean_title = re.sub(r'[<>:"/\\|?*]', '_', video_title)
        clean_title = re.sub(r'\s+', '_', clean_title)
        clean_title = clean_title[:100]  # Limiter la longueur
        
        # Format: yyyy-mm-dd_nom de la video
        date_str = datetime.now().strftime('%Y-%m-%d')
        folder_name = f"{date_str}_{clean_title}"
        
        # Créer le dossier
        output_dir = base_dir / folder_name
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Récupérer la frame - chercher la vidéo existante
        existing_video = self._find_existing_video(video_id)
        if existing_video:
            video_path = existing_video
        else:
            info_path = self._get_info_path(video_id)
            if not info_path.exists():
                raise FileNotFoundError(f"Vidéo {video_id} non trouvée")
            
            with open(info_path, 'r') as f:
                info = json.load(f)
            
            title = info.get('title', video_title)
            video_path = self._get_video_path(video_id, title)
            
            if not video_path.exists():
                raise FileNotFoundError(f"Vidéo {video_id} non trouvée")
        
        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            raise Exception("Impossible d'ouvrir la vidéo")
        
        # Aller à la frame spécifiée
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()
        cap.release()
        
        if not ret or frame is None:
            raise Exception(f"Impossible de lire la frame {frame_number}")
        
        # Nom du fichier avec timestamp et numéro de frame
        timestamp = datetime.now().strftime('%H%M%S')
        filename = f"frame_{frame_number:06d}_{timestamp}.jpg"
        filepath = output_dir / filename
        
        # Sauvegarder en JPG avec qualité maximale (100)
        cv2.imwrite(str(filepath), frame, [cv2.IMWRITE_JPEG_QUALITY, 100])
        
        return str(filepath)
    
    def cleanup(self, video_id: Optional[str] = None):
        """Supprime une vidéo du cache."""
        if video_id:
            info_path = self._get_info_path(video_id)
            if info_path.exists():
                with open(info_path, 'r') as f:
                    info = json.load(f)
                title = info.get('title', 'Unknown')
                video_path = self._get_video_path(video_id, title)
                if video_path.exists():
                    video_path.unlink()
                info_path.unlink()
        else:
            # Nettoyer tout (attention: supprime toutes les vidéos)
            for file in self.videos_dir.glob("*"):
                if file.is_file():
                    file.unlink()




