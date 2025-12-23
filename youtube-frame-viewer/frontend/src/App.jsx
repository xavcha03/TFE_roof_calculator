import React, { useState } from 'react'
import VideoViewer from './components/VideoViewer'
import Controls from './components/Controls'
import './styles/App.css'

function App() {
  const [videoUrl, setVideoUrl] = useState('')
  const [videoId, setVideoId] = useState(null)
  const [currentFrame, setCurrentFrame] = useState(0)
  const [totalFrames, setTotalFrames] = useState(0)
  const [fps, setFps] = useState(30)
  const [duration, setDuration] = useState(0)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [videoTitle, setVideoTitle] = useState('')
  const [inPoint, setInPoint] = useState(null)
  const [outPoint, setOutPoint] = useState(null)
  const [capturingMultiple, setCapturingMultiple] = useState(false)
  const [capturingEvery5, setCapturingEvery5] = useState(false)

  const handleLoadVideo = async () => {
    if (!videoUrl.trim()) {
      setError('Veuillez entrer une URL YouTube')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const response = await fetch('http://localhost:8000/api/load-video', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url: videoUrl }),
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Erreur lors du chargement de la vidéo')
      }

      const data = await response.json()
      setVideoId(data.video_id)
      setTotalFrames(data.total_frames)
      setFps(data.fps)
      setDuration(data.duration)
      setVideoTitle(data.title)
      setCurrentFrame(0)
      setInPoint(null)
      setOutPoint(null)
    } catch (err) {
      setError(err.message)
      setVideoId(null)
    } finally {
      setLoading(false)
    }
  }

  const handleFrameChange = (newFrame) => {
    if (newFrame >= 0 && newFrame < totalFrames) {
      setCurrentFrame(newFrame)
    }
  }

  const formatTime = (frameNumber) => {
    const seconds = frameNumber / fps
    const minutes = Math.floor(seconds / 60)
    const secs = Math.floor(seconds % 60)
    const ms = Math.floor((seconds % 1) * 1000)
    return `${minutes}:${secs.toString().padStart(2, '0')}.${ms.toString().padStart(3, '0')}`
  }

  const handleSetInPoint = () => {
    setInPoint(currentFrame)
  }

  const handleSetOutPoint = () => {
    setOutPoint(currentFrame)
  }

  const handleCaptureMultiple = async () => {
    if (inPoint === null || outPoint === null) {
      alert('Veuillez définir les points IN et OUT d\'abord')
      return
    }

    if (inPoint >= outPoint) {
      alert('Le point IN doit être avant le point OUT')
      return
    }

    setCapturingMultiple(true)
    
    try {
      // Calculer les 10 frames à capturer (réparties équitablement entre IN et OUT)
      const frameCount = outPoint - inPoint + 1
      const framesToCapture = []
      
      if (frameCount <= 10) {
        // Si moins de 10 frames, capturer toutes
        for (let i = inPoint; i <= outPoint; i++) {
          framesToCapture.push(i)
        }
      } else {
        // Répartir équitablement sur 10 points
        for (let i = 0; i < 10; i++) {
          const position = i / 9 // 0 à 1
          const frameNum = Math.round(inPoint + (outPoint - inPoint) * position)
          framesToCapture.push(frameNum)
        }
      }
      
      // Capturer toutes les frames
      const capturedFiles = []
      for (let i = 0; i < framesToCapture.length; i++) {
        const frameNum = framesToCapture[i]
        
        try {
          const response = await fetch('http://localhost:8000/api/capture-frame', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
            },
            body: JSON.stringify({
              video_id: videoId,
              frame_number: frameNum,
              video_title: videoTitle,
            }),
          })

          if (!response.ok) {
            const errorData = await response.json()
            throw new Error(errorData.detail || `Erreur lors de la capture de la frame ${frameNum}`)
          }

          const data = await response.json()
          capturedFiles.push(data.filepath)
        } catch (err) {
          console.error(`Erreur frame ${frameNum}:`, err)
        }
      }

      alert(`${capturedFiles.length} frames capturées avec succès!\nPremier fichier: ${capturedFiles[0]}`)
    } catch (err) {
      alert(`Erreur: ${err.message}`)
    } finally {
      setCapturingMultiple(false)
    }
  }

  const handleCaptureEvery5Frames = async () => {
    if (inPoint === null || outPoint === null) {
      alert('Veuillez définir les points IN et OUT d\'abord')
      return
    }

    if (inPoint >= outPoint) {
      alert('Le point IN doit être avant le point OUT')
      return
    }

    setCapturingEvery5(true)
    
    try {
      // Calculer toutes les frames à capturer (toutes les 5 frames)
      const framesToCapture = []
      for (let frameNum = inPoint; frameNum <= outPoint; frameNum += 5) {
        framesToCapture.push(frameNum)
      }
      
      if (framesToCapture.length === 0) {
        alert('Aucune frame à capturer entre IN et OUT')
        setCapturingEvery5(false)
        return
      }
      
      // Capturer toutes les frames
      const capturedFiles = []
      for (let i = 0; i < framesToCapture.length; i++) {
        const frameNum = framesToCapture[i]
        
        try {
          const response = await fetch('http://localhost:8000/api/capture-frame', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
            },
            body: JSON.stringify({
              video_id: videoId,
              frame_number: frameNum,
              video_title: videoTitle,
            }),
          })

          if (!response.ok) {
            const errorData = await response.json()
            throw new Error(errorData.detail || `Erreur lors de la capture de la frame ${frameNum}`)
          }

          const data = await response.json()
          capturedFiles.push(data.filepath)
        } catch (err) {
          console.error(`Erreur frame ${frameNum}:`, err)
        }
      }

      alert(`${capturedFiles.length} frames capturées avec succès (toutes les 5 frames)!\nPremier fichier: ${capturedFiles[0]}`)
    } catch (err) {
      alert(`Erreur: ${err.message}`)
    } finally {
      setCapturingEvery5(false)
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>YouTube Frame Viewer</h1>
        <div className="url-input-container">
          <input
            type="text"
            value={videoUrl}
            onChange={(e) => setVideoUrl(e.target.value)}
            placeholder="Entrez l'URL YouTube..."
            className="url-input"
            onKeyPress={(e) => e.key === 'Enter' && handleLoadVideo()}
            disabled={loading}
          />
          <button
            onClick={handleLoadVideo}
            disabled={loading || !videoUrl.trim()}
            className="load-button"
          >
            {loading ? 'Chargement...' : 'Charger'}
          </button>
        </div>
        {error && <div className="error-message">{error}</div>}
        {videoTitle && <div className="video-title">{videoTitle}</div>}
      </header>

      {videoId && (
        <main className="app-main">
          <VideoViewer
            videoId={videoId}
            frameNumber={currentFrame}
            loading={loading}
            videoTitle={videoTitle}
            onCapture={(filepath) => {
              console.log('Frame capturée:', filepath)
            }}
          />
          <Controls
            currentFrame={currentFrame}
            totalFrames={totalFrames}
            onFrameChange={handleFrameChange}
            fps={fps}
            formatTime={formatTime}
            inPoint={inPoint}
            outPoint={outPoint}
            onSetInPoint={handleSetInPoint}
            onSetOutPoint={handleSetOutPoint}
            onCaptureMultiple={handleCaptureMultiple}
            capturingMultiple={capturingMultiple}
            onCaptureEvery5Frames={handleCaptureEvery5Frames}
            capturingEvery5={capturingEvery5}
          />
        </main>
      )}

      {!videoId && !loading && (
        <div className="welcome-message">
          <p>Entrez une URL YouTube pour commencer</p>
        </div>
      )}
    </div>
  )
}

export default App




