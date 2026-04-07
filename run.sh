#!/bin/bash
set -e

echo "=== Nacht Detect — Starting ==="

# Check Python dependencies
if ! pip show fastapi &>/dev/null; then
    echo "[setup] Installing Python dependencies..."
    pip install -r requirements.txt
fi

# Check frontend dependencies
if [ ! -d "frontend/node_modules" ]; then
    echo "[setup] Installing frontend dependencies..."
    cd frontend && npm install && cd ..
fi

# Start backend
echo "[backend] Starting on port 8000..."
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!

# Start frontend
echo "[frontend] Starting on port 5173..."
cd frontend && npm run dev &
FRONTEND_PID=$!

echo "=== Backend: http://localhost:8000 ==="
echo "=== Frontend: http://localhost:5173 ==="

# Trap to clean up both processes
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null" EXIT
wait
