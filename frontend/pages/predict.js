import { useState } from 'react'
import Head from 'next/head'
import Link from 'next/link'

export default function Predict() {
  const [file, setFile] = useState(null)
  const [preview, setPreview] = useState(null)
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      setFile(selectedFile)
      setError(null)
      setResults(null)
      
      // Créer une preview
      const reader = new FileReader()
      reader.onloadend = () => {
        setPreview(reader.result)
      }
      reader.readAsDataURL(selectedFile)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    
    if (!file) {
      setError('Veuillez sélectionner une image')
      return
    }

    setLoading(true)
    setError(null)

    const formData = new FormData()
    formData.append('image', file)

    try {
      const response = await fetch('http://localhost:5000/api/predict', {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.error || 'Erreur lors de la prédiction')
      }

      setResults(data)
    } catch (err) {
      setError(err.message || 'Une erreur est survenue')
      console.error('Erreur:', err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <Head>
        <title>Prédiction - Segmentation de Toits</title>
        <meta name="description" content="Uploadez une image pour segmenter les toits" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </Head>

      <header className="header">
        <nav className="nav">
          <h1>🏠 Segmentation de Toits</h1>
          <ul className="nav-links">
            <li><Link href="/">Accueil</Link></li>
            <li><Link href="/predict">Prédiction</Link></li>
          </ul>
        </nav>
      </header>

      <main className="container">
        <div className="card">
          <h1>Prédiction de Segmentation</h1>
          <p style={{ marginTop: '1rem', color: '#666' }}>
            Uploadez une image contenant un toit pour obtenir sa segmentation
          </p>
        </div>

        <div className="card">
          <form onSubmit={handleSubmit}>
            <div className="input-file">
              <input
                type="file"
                id="image-upload"
                accept="image/*"
                onChange={handleFileChange}
                disabled={loading}
              />
              <label htmlFor="image-upload">
                {file ? file.name : 'Sélectionner une image'}
              </label>
            </div>

            {preview && (
              <div style={{ marginTop: '1rem' }}>
                <img 
                  src={preview} 
                  alt="Preview" 
                  style={{ maxWidth: '100%', maxHeight: '400px', borderRadius: '4px' }}
                />
              </div>
            )}

            <button 
              type="submit" 
              className="btn" 
              disabled={!file || loading}
              style={{ marginTop: '1rem' }}
            >
              {loading ? 'Traitement en cours...' : 'Lancer la prédiction'}
            </button>
          </form>

          {error && (
            <div className="error">
              <strong>Erreur :</strong> {error}
            </div>
          )}
        </div>

        {results && (
          <>
            <div className="card">
              <h2>Résultats</h2>
              <div className="stats">
                <div className="stat-item">
                  <div className="stat-label">Pixels de toit détectés</div>
                  <div className="stat-value">{results.roof_pixels.toLocaleString()}</div>
                </div>
                <div className="stat-item">
                  <div className="stat-label">Seuil utilisé</div>
                  <div className="stat-value">{results.threshold}</div>
                </div>
              </div>
            </div>

            <div className="results-grid">
              <div className="result-card">
                <h3>Image originale</h3>
                <img 
                  src={`data:image/png;base64,${results.image}`} 
                  alt="Original" 
                  className="result-image"
                />
              </div>

              <div className="result-card">
                <h3>Masque de probabilité</h3>
                <img 
                  src={`data:image/png;base64,${results.probability_mask}`} 
                  alt="Probability mask" 
                  className="result-image"
                />
                <p style={{ marginTop: '0.5rem', fontSize: '0.9rem', color: '#666' }}>
                  Carte de probabilité (plus clair = plus probable)
                </p>
              </div>

              <div className="result-card">
                <h3>Masque binaire</h3>
                <img 
                  src={`data:image/png;base64,${results.binary_mask}`} 
                  alt="Binary mask" 
                  className="result-image"
                />
                <p style={{ marginTop: '0.5rem', fontSize: '0.9rem', color: '#666' }}>
                  Masque final après seuillage (blanc = toit détecté)
                </p>
              </div>
            </div>
          </>
        )}

        {loading && (
          <div className="card">
            <div className="loading">
              <p>⏳ Traitement de l'image en cours...</p>
              <p style={{ fontSize: '0.9rem', color: '#666', marginTop: '0.5rem' }}>
                Cela peut prendre quelques secondes
              </p>
            </div>
          </div>
        )}
      </main>
    </>
  )
}





