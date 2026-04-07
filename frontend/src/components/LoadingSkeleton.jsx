import React from "react";

export default function LoadingSkeleton({ rows = 3 }) {
    return (
        <div className="space-y-3 p-4 animate-fade-in">
            {Array.from({ length: rows }).map((_, i) => (
                <div key={i} className="flex gap-3 items-center">
                    <div className="w-10 h-10 rounded-xl bg-slate-800/60 animate-pulse" />
                    <div className="flex-1 space-y-2">
                        <div className="h-3 bg-slate-800/60 rounded-lg animate-pulse" style={{ width: `${70 + Math.random() * 30}%` }} />
                        <div className="h-2 bg-slate-800/40 rounded-lg animate-pulse" style={{ width: `${40 + Math.random() * 40}%` }} />
                    </div>
                </div>
            ))}
        </div>
    );
}
