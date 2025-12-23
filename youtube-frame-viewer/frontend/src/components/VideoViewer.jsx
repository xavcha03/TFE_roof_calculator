import React, { useState, useEffect } from 'react'

function VideoViewer({ videoId, frameNumber, loading, videoTitle, onCapture }) {
  const [frameUrl, setFrameUrl] = useState(null)
  const [frameLoading, setFrameLoading] = useState(false)
  const [error, setError] = useState(null)
  const [capturing, setCapturing] = useState(false)

  useEffect(() => {
    if (!videoId || frameNumber === null) {
      setFrameUrl(null)
      return
    }

    setFrameLoading(true)
    setError(null)

    const loadFrame = async () => {
      try {
        const response = await fetch(
          `http://localhost:8000/api/frame/${videoId}/${frameNumber}`
        )

        if (!response.ok) {
          throw new Error('Erreur lors du chargement de la frame')
        }

        const blob = await response.blob()
        const url = URL.createObjectURL(blob)
        
        // Libérer l'ancienne URL pour éviter les fuites mémoire
        if (frameUrl) {
          URL.revokeObjectURL(frameUrl)
        }
        
        setFrameUrl(url)
      } catch (err) {
        setError(err.message)
        setFrameUrl(null)
      } finally {
        setFrameLoading(false)
      }
    }

    loadFrame()

    // Cleanup: révoquer l'URL lors du démontage
    return () => {
      if (frameUrl) {
        URL.revokeObjectURL(frameUrl)
      }
    }
  }, [videoId, frameNumber])

  const handleCapture = async () => {
    if (!videoId || frameNumber === null || !videoTitle) {
      return
    }

    setCapturing(true)
    try {
      const response = await fetch('http://localhost:8000/api/capture-frame', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          video_id: videoId,
          frame_number: frameNumber,
          video_title: videoTitle,
        }),
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Erreur lors de la capture')
      }

      const data = await response.json()
      if (onCapture) {
        onCapture(data.filepath)
      }
      alert(`Frame sauvegardée avec succès!\n${data.filepath}`)
    } catch (err) {
      alert(`Erreur: ${err.message}`)
    } finally {
      setCapturing(false)
    }
  }

  return (
    <div className="video-viewer">
      {frameLoading && (
        <div className="frame-loading">
          <div className="spinner"></div>
          <p>Chargement de la frame...</p>
        </div>
      )}
      {error && (
        <div className="frame-error">
          <p>Erreur: {error}</p>
        </div>
      )}
      {frameUrl && !frameLoading && (
        <div className="frame-container">
          <img
            src={frameUrl}
            alt={`Frame ${frameNumber}`}
            className="frame-image"
            onClick={handleCapture}
            style={{ cursor: 'pointer' }}
            title="Cliquez pour capturer cette frame"
          />
          {capturing && (
            <div className="capture-overlay">
              <div className="spinner"></div>
              <p>Capture en cours...</p>
            </div>
          )}
        </div>
      )}
      {!frameUrl && !frameLoading && !error && (
        <div className="no-frame">
          <p>Aucune frame à afficher</p>
        </div>
      )}
    </div>
  )
}

export default VideoViewer




