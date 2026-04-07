from typing import Dict, Optional

def fuse_scores(
    phase1_scores: Dict[str, float],
    contagion_scores: Dict[str, float],
    ml_weight: float = 0.6,
    contagion_weight: float = 0.4
) -> Dict[str, float]:
    """Combines Isolation Forest scores with Graph Contagion scores.
    
    Args:
        phase1_scores: Raw ML anomaly scores per account
        contagion_scores: Propagated risk scores from graph neighbors  
        ml_weight: Weight for ML component (default 0.6)
        contagion_weight: Weight for contagion component (default 0.4)
    
    Returns:
        Fused scores per account in range [0, 100]
    """
    max_cont = max(contagion_scores.values()) if contagion_scores else 1.0
    final = {}
    for acc in phase1_scores:
        p1 = phase1_scores[acc]
        p2 = (contagion_scores.get(acc, 0.0) / max_cont) * 100.0 if max_cont > 0 else 0
        final[acc] = ml_weight * p1 + contagion_weight * p2
    return final
