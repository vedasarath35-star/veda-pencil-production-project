# Pencil Production Line - Advanced Programming Project

Student: Veda Sarath  
Matriculation Number: 100007156  
Course: Applied Mechatronics  
Date: June 2026

## What this project contains
- Static website with multiple dashboard-style pages
- HMI simulation with Start, Stop, Reset and Repair Fault controls
- Production dashboard with graphs
- Quality control page
- Python backend state-machine simulation
- PDF documentation

## How to open locally
1. Download and unzip the project folder.
2. Open `index.html` in Chrome.
3. Go to the HMI page and click Start.
4. Go to the Dashboard page to see charts and live values.

## How to publish on GitHub Pages
1. Create a GitHub account or log in.
2. Create a new public repository named `pencil-production-line`.
3. Upload all files from this folder to the repository.
4. Go to Settings > Pages.
5. Under Branch, choose `main` and `/root`, then click Save.
6. Wait 1-3 minutes.
7. Your website will be available at `https://YOURUSERNAME.github.io/pencil-production-line/`.

## Python backend
Run this command inside the `python_backend` folder:

```bash
python simulation.py
```

It prints line-protocol-style values similar to what would be sent to InfluxDB/Grafana.
