import { useState, useCallback, useEffect, useRef } from 'react'
import './App.css';

function App() {
  const passwordRef = useRef(null)
  const [number, numberAllowed] = useState(false);
  const [charater, charaterAllowed] = useState(false);
  const [length, lengthAllowed] = useState(8);
  const [password, setPassword] = useState("");
  const GenPass = useCallback (() => {
    let pass = ""
    let str = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    if (number) str += "0123456789"
    if (charater) str += "`~!@#$%^&*()[]{};:?/"

    for (let i = 0; i < length; i++) {
      let char = Math.floor(Math.random() * str.length)
      pass += str.charAt(char)
    }
    setPassword(pass)
  }, [number, charater, length])

 useEffect(() => {
  GenPass()
 }, [number, charater, length])

const copyToClipboard = useCallback(async () => {
  passwordRef.current?.select()

  try {
    await navigator.clipboard.writeText(password)
    // alert("Password copied!")
  } catch (error) {
    console.error("Copy failed:", error)
  }
}, [password])
  return (
   <>
   <div className="box">
    <div className="passtext">
      Password Generator
    </div>
    <div className="input-row">
    <input className="input" type="text" placeholder="Enter Password" value={password} readOnly ref={passwordRef} />
    <button onClick={copyToClipboard} className="copy">Copy</button>
    </div>
    <div className="dependencies">
      <label> <input type="range" min="1" max="100" value={length} onChange={(e)=> lengthAllowed(Number(e.target.value))} />Length : {length}</label>
      <label> <input type='checkbox' defaultChecked={charater} onChange={()=>{
        charaterAllowed((prev)=> !prev )
      }} /> Character</label>
      <label> <input type="checkbox" defaultChecked={number} onChange={()=>{
        numberAllowed((prev) => !prev)
      }}/> Number</label>
    </div>
   </div>
   </>
  )
}

export default App
