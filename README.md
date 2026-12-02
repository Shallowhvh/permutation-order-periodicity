# Operation Cycle

[Exact Modular Periodicity of the Sum of Permutation Orders](PAPER.md) studies [OEIS A060014](https://oeis.org/A060014), the sequence $a(n)=\sum_{\pi\in S_n}\operatorname{ord}(\pi)$, with $a(0)=1$.

For every positive integer modulus $m$, the least eventual period is
$$
P_{\min}(m)=
\begin{cases}
m/2 & m\equiv 2\pmod 4,\\
m & \text{otherwise}.
\end{cases}
$$

For every integer $e\ge2$, the first index from which the sequence is periodic modulo $2^e$ is exactly $4e-6$. For odd primes $p$ and integers $e\ge2$, the exact preperiod remains open in general. The proved upper bound is
$$
N_1(p^e)=p\left(e-1+\left\lfloor\frac{e-2}{p-1}\right\rfloor\right).
$$

Neon (Gemini) developed the proofs in the phase reports. Claude independently reviewed the argument and wrote separate verification scripts. Codex consolidated the manuscript and reran the checks. This AI-assisted research has not undergone human peer review. No priority is claimed. The manuscript credits Isaac Saffold's conjecture, Alois P. Heinz's recurrence, Natalia L. Skirrow's earlier proof of eventual periodicity (crediting Peter Luschny), and the classical literature on group actions and permutation root counts.

## Reproduce the checks

From the repository root, use Python 3.9 or newer. The scripts use the standard library. Keep assertions enabled and run Phase III without isolated mode so that it can import its sibling module.

```bash
python3 verify.py
python3 verify_phase3.py
python3 claude_review_check.py
python3 claude_phase2_check.py
python3 claude_final_check.py
```

The scripts check finite cases and cross-check computation methods. The general results have self-contained proofs in the manuscript.

## Research archive

- [Phase I proof](PROOF.md), [Phase II report](PHASE_II_REPORT.md), [Phase III report](PHASE_III_REPORT.md)
- Claude's [Phase I review](CLAUDE_PEER_REVIEW.md), [Phase II review](PHASE_II_PEER_REVIEW.md), and [final review](FINAL_PEER_REVIEW.md)
- [Discovery notes](DISCOVERY.md) and [source notes](SOURCES.md)

The reports and scripts are retained as historical records. Earlier period claims and literature assessments reflect their stage of the investigation. Read the consolidated manuscript for the current statements, hypotheses, notation and attribution.

Use [CITATION.cff](CITATION.cff) to cite the release. No separate reuse license has been declared. Third-party works are cited under their own terms.
