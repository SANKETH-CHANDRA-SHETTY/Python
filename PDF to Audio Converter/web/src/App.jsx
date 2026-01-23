import { useState } from 'react'
import './App.css'

function App() {
  const [File,setFile]=useState(null);

  const Backend_API_upload = import.meta.env.VITE_Backend_API_Upload;

  function handleFileUpload(e){
    setFile(e.target.files[0])
  }

  async function handleConvert() {
    const formData = new FormData();
    formData.append("pdf", File);

    const res = await fetch(Backend_API_upload, {
      method: "POST",
      body: formData
    });

    const audioUrl = URL.createObjectURL(await res.blob());

    Object.assign(document.createElement("a"), {
      href: audioUrl,
      download: "audio.mp3"
    }).click();
  }

  return (
    <>
      <div>
        <h1>PDF TO AUDIO CONVERTER</h1>
        <input type="file" accept="application/pdf" onChange={handleFileUpload}/>
        <br/><br/>
        <button type="submit" onClick={handleConvert}>Convert</button>
      </div>
    </>
  )
}

export default App
