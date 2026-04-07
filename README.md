# Nacht Detect — GNN-Powered Financial Forensics

A real-time money muling detection engine combining Graph Neural Networks, XGBoost, and 3D network visualization to identify and reconstruct fraud ring operations.

## Architecture

```
┌──────────────────────────────────────────────────┐
│  Frontend (React + Vite + TailwindCSS)           │
│  ├── 3D Graph Visualization (Three.js)           │
│  ├── Gemini AI Analyst (Streaming Chat)          │
│  └── Crime Reconstruction Replay                 │
├──────────────────────────────────────────────────┤
│  Backend (FastAPI + Python)                      │
│  ├── Graph Construction (NetworkX)               │
│  ├── Detection Pipeline                          │
│  │   ├── Circular Fund Routing                   │
│  │   ├── Smurfing / Fan-in / Fan-out             │
│  │   ├── Layered Shell Networks                  │
│  │   └── Mule Collector Detection                │
│  ├── ML Scoring                                  │
│  │   ├── XGBoost + Node2Vec Embeddings           │
│  │   ├── GNN (Graph Convolutional Network)       │
│  │   └── Segment-of-One Receiver Profiling       │
│  └── Report Generation & Export                  │
└──────────────────────────────────────────────────┘
```

## Features

- **Multi-Model Detection**: XGBoost, GNN, Isolation Forest, and rule-based detection working in ensemble
- **3D Network Visualization**: Interactive force-directed graph with role-based coloring
- **Crime Reconstruction**: Step-by-step money trail replay with role classification
- **AI Analyst**: Gemini-powered investigative chatbot with ring-specific context
- **Receiver-Side Detection**: Segment-of-One profiling and rapid exit monitoring
- **Cross-Ring Analysis**: Network-wide pattern detection across fraud rings

## Quick Start

```bash
# Install all dependencies
make install

# Start both backend and frontend
make dev

# Or start individually
make backend   # http://localhost:8000
make frontend  # http://localhost:5173
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check with version |
| GET | `/sample` | Run analysis on sample dataset |
| POST | `/detect` | Upload CSV for analysis |
| GET | `/report.json` | Download full report |
| GET | `/export/full` | Full network report |
| GET | `/export/accounts` | Suspicious accounts list |
| GET | `/export/patterns` | Cross-ring patterns |
| GET | `/export/ring/:id` | Per-ring detailed report |

## Tech Stack

**Backend**: Python, FastAPI, NetworkX, XGBoost, Node2Vec, scikit-learn, Pandas
**Frontend**: React 19, Vite, TailwindCSS, Three.js, react-force-graph-3d, Cytoscape
**AI**: Google Gemini 2.0 Flash (streaming)
**Deployment**: Vercel (frontend), Render/Railway (backend)
