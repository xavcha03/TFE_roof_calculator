from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel, HttpUrl
from typing import Optional
import uvicorn
from utils.video_processor import VideoProcessor

app = FastAPI(title="YouTube Frame Viewer API")

# Configuration CORS pour permettre les requêtes depuis le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Instance globale du processeur vidéo
processor = VideoProcessor()


class VideoRequest(BaseModel):
    url: str


class CaptureRequest(BaseModel):
    video_id: str
    frame_number: int
    video_title: str


class VideoInfo(BaseModel):
    video_id: str
    total_frames: int
    fps: float
    duration: float
    width: int
    height: int
    title: str


@app.post("/api/load-video", response_model=VideoInfo)
async def load_video(request: VideoRequest):
    """
    Télécharge une vidéo YouTube et extrait ses informations.
    """
    try:
        # Télécharger la vidéo
        video_id, info = processor.download_video(request.url)
        
        # Extraire les informations détaillées sur les frames
        frame_info = processor.extract_frame_info(video_id)
        
        return VideoInfo(
            video_id=video_id,
            total_frames=frame_info.get('total_frames', 0),
            fps=frame_info.get('fps', 30),
            duration=frame_info.get('duration', 0),
            width=frame_info.get('width', 0),
            height=frame_info.get('height', 0),
            title=frame_info.get('title', 'Unknown')
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/frame/{video_id}/{frame_number}")
async def get_frame(video_id: str, frame_number: int):
    """
    Récupère une frame spécifique de la vidéo.
    """
    try:
        if frame_number < 0:
            raise HTTPException(status_code=400, detail="Le numéro de frame doit être positif")
        
        frame_data = processor.get_frame(video_id, frame_number)
        
        return Response(
            content=frame_data,
            media_type="image/jpeg"
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Vidéo non trouvée")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/video-info/{video_id}")
async def get_video_info(video_id: str):
    """
    Récupère les informations sur une vidéo chargée.
    """
    try:
        info = processor.extract_frame_info(video_id)
        return info
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Vidéo non trouvée")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/capture-frame")
async def capture_frame(request: CaptureRequest):
    """
    Capture la frame actuelle et la sauvegarde dans un dossier formaté.
    """
    try:
        filepath = processor.save_frame_to_disk(
            request.video_id,
            request.frame_number,
            request.video_title
        )
        return {
            "message": "Frame sauvegardée avec succès",
            "filepath": filepath
        }
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Vidéo non trouvée")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/video/{video_id}")
async def delete_video(video_id: str):
    """
    Supprime une vidéo du cache.
    """
    try:
        processor.cleanup(video_id)
        return {"message": "Vidéo supprimée"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
async def root():
    return {"message": "YouTube Frame Viewer API"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)




