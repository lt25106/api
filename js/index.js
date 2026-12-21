import express from 'express'
import fs from 'fs'
const app = express()
const code = await fetch("https://cdn.jsdelivr.net/gh/lt25106/api@main/js/index.js")

const template = fs.readFileSync('../template.html', 'utf-8')
  .replaceAll("__LANGNAME__", "JavaScript")
  .replaceAll("__CLASSNAME__", "js")
  .replaceAll("__CODE__", await code.text())

app.get("/", (req, res) => {
  res.send(template)
})
app.listen(3000, () => {
  console.log("http://localhost:3000")
})
