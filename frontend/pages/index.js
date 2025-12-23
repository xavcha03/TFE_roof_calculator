import Head from 'next/head'
import Link from 'next/link'

export default function Home() {
  return (
    <>
      <Head>
        <title>Segmentation de Toits - Projet TFE</title>
        <meta name="description" content="Application de segmentation de toits utilisant un modèle U-Net" />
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
          <h1>Projet de Segmentation de Toits</h1>
          <p style={{ fontSize: '1.2rem', marginTop: '1rem', color: '#666' }}>
            Application de deep learning pour la détection et la segmentation de toits dans des images aériennes
          </p>
        </div>

        <div className="card">
          <h2>📋 À propos du projet</h2>
          <p style={{ marginTop: '1rem', lineHeight: '1.8' }}>
            Ce projet utilise un modèle de deep learning basé sur l'architecture <strong>U-Net</strong> pour 
            segmenter automatiquement les toits dans des images aériennes. Le modèle a été entraîné sur un 
            dataset de 748 images annotées contenant des toits, panneaux solaires et fenêtres.
          </p>
        </div>

        <div className="card">
          <h2>🔬 Architecture du modèle</h2>
          <p style={{ marginTop: '1rem', lineHeight: '1.8' }}>
            Le modèle U-Net utilisé est une architecture de segmentation sémantique qui :
          </p>
          <ul style={{ marginTop: '1rem', paddingLeft: '2rem', lineHeight: '1.8' }}>
            <li>Prend en entrée des images de taille <strong>256x256 pixels</strong></li>
            <li>Retourne un masque de probabilité indiquant la présence de toits</li>
            <li>Utilise un seuil de <strong>0.45</strong> pour binariser les prédictions</li>
            <li>Calcule le nombre de pixels de toit détectés</li>
          </ul>
        </div>

        <div className="card">
          <h2>📊 Dataset et entraînement</h2>
          <p style={{ marginTop: '1rem', lineHeight: '1.8' }}>
            Le modèle a été entraîné sur le dataset <strong>Roof Seg 2 v3</strong> de Roboflow, 
            qui contient :
          </p>
          <ul style={{ marginTop: '1rem', paddingLeft: '2rem', lineHeight: '1.8' }}>
            <li><strong>748 images</strong> annotées</li>
            <li>Annotations pour toits, panneaux solaires et fenêtres</li>
            <li>Format YOLOv8</li>
            <li>Augmentations de données (flip horizontal à 50%)</li>
          </ul>
        </div>

        <div className="card">
          <h2>🎯 Utilisation</h2>
          <p style={{ marginTop: '1rem', lineHeight: '1.8' }}>
            Pour utiliser l'application :
          </p>
          <ol style={{ marginTop: '1rem', paddingLeft: '2rem', lineHeight: '1.8' }}>
            <li>Allez sur la page <Link href="/predict" style={{ color: '#0070f3' }}>Prédiction</Link></li>
            <li>Uploadez une image contenant un toit</li>
            <li>Visualisez les résultats : l'image originale, le masque de probabilité, et le masque binaire</li>
            <li>Consultez les statistiques (nombre de pixels de toit détectés)</li>
          </ol>
        </div>

        <div className="card">
          <h2>🛠️ Technologies utilisées</h2>
          <div style={{ marginTop: '1rem', display: 'flex', flexWrap: 'wrap', gap: '1rem' }}>
            <span style={{ background: '#f0f0f0', padding: '0.5rem 1rem', borderRadius: '4px' }}>TensorFlow</span>
            <span style={{ background: '#f0f0f0', padding: '0.5rem 1rem', borderRadius: '4px' }}>Keras</span>
            <span style={{ background: '#f0f0f0', padding: '0.5rem 1rem', borderRadius: '4px' }}>U-Net</span>
            <span style={{ background: '#f0f0f0', padding: '0.5rem 1rem', borderRadius: '4px' }}>Flask</span>
            <span style={{ background: '#f0f0f0', padding: '0.5rem 1rem', borderRadius: '4px' }}>Next.js</span>
            <span style={{ background: '#f0f0f0', padding: '0.5rem 1rem', borderRadius: '4px' }}>React</span>
          </div>
        </div>

        <div className="card" style={{ textAlign: 'center', marginTop: '2rem' }}>
          <Link href="/predict">
            <button className="btn" style={{ fontSize: '1.2rem', padding: '1rem 2rem' }}>
              Commencer une prédiction →
            </button>
          </Link>
        </div>
      </main>
    </>
  )
}





