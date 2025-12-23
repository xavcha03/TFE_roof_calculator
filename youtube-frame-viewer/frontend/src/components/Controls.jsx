import React from 'react'

function Controls({
  currentFrame,
  totalFrames,
  onFrameChange,
  fps,
  formatTime,
  inPoint,
  outPoint,
  onSetInPoint,
  onSetOutPoint,
  onCaptureMultiple,
  capturingMultiple,
  onCaptureEvery5Frames,
  capturingEvery5,
}) {
  const handlePrevious = () => {
    if (currentFrame > 0) {
      onFrameChange(currentFrame - 1)
    }
  }

  const handleNext = () => {
    if (currentFrame < totalFrames - 1) {
      onFrameChange(currentFrame + 1)
    }
  }

  const handleSliderChange = (e) => {
    const newFrame = parseInt(e.target.value)
    onFrameChange(newFrame)
  }

  const handleInputChange = (e) => {
    const value = parseInt(e.target.value)
    if (!isNaN(value) && value >= 0 && value < totalFrames) {
      onFrameChange(value)
    }
  }

  return (
    <div className="controls">
      <div className="controls-info">
        <div className="frame-counter">
          Frame: <strong>{currentFrame}</strong> / {totalFrames - 1}
        </div>
        <div className="time-display">
          Temps: <strong>{formatTime(currentFrame)}</strong>
        </div>
      </div>

      <div className="controls-navigation">
        <button
          onClick={handlePrevious}
          disabled={currentFrame === 0}
          className="nav-button prev-button"
        >
          ← Précédent
        </button>

        <div className="slider-container">
          <input
            type="range"
            min="0"
            max={totalFrames - 1}
            value={currentFrame}
            onChange={handleSliderChange}
            className="frame-slider"
          />
        </div>

        <button
          onClick={handleNext}
          disabled={currentFrame >= totalFrames - 1}
          className="nav-button next-button"
        >
          Suivant →
        </button>
      </div>

      <div className="controls-input">
        <label>
          Aller à la frame:
          <input
            type="number"
            min="0"
            max={totalFrames - 1}
            value={currentFrame}
            onChange={handleInputChange}
            className="frame-input"
          />
        </label>
      </div>

      <div className="controls-markers">
        <div className="markers-section">
          <h3>Points de marquage</h3>
          <div className="markers-buttons">
            <button
              onClick={onSetInPoint}
              className={`marker-button in-button ${inPoint === currentFrame ? 'active' : ''}`}
            >
              {inPoint !== null ? `IN: ${inPoint} (${formatTime(inPoint)})` : 'Marquer IN'}
            </button>
            <button
              onClick={onSetOutPoint}
              className={`marker-button out-button ${outPoint === currentFrame ? 'active' : ''}`}
            >
              {outPoint !== null ? `OUT: ${outPoint} (${formatTime(outPoint)})` : 'Marquer OUT'}
            </button>
          </div>
          <div className="markers-info">
            {inPoint !== null && (
              <span className="marker-info in-info">IN: Frame {inPoint}</span>
            )}
            {outPoint !== null && (
              <span className="marker-info out-info">OUT: Frame {outPoint}</span>
            )}
          </div>
        </div>

        <div className="capture-multiple-section">
          <button
            onClick={onCaptureMultiple}
            disabled={inPoint === null || outPoint === null || capturingMultiple || capturingEvery5}
            className="capture-multiple-button"
          >
            {capturingMultiple ? 'Capture en cours...' : 'Capturer 10 frames (IN→OUT)'}
          </button>
          <button
            onClick={onCaptureEvery5Frames}
            disabled={inPoint === null || outPoint === null || capturingMultiple || capturingEvery5}
            className="capture-multiple-button capture-every5-button"
          >
            {capturingEvery5 ? 'Capture en cours...' : 'Capturer toutes les 5 frames (IN→OUT)'}
          </button>
        </div>
      </div>
    </div>
  )
}

export default Controls




