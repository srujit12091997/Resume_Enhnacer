import { useEffect, useState } from "react";
import { analyze } from "../api";

type Suggestion = {
  bullet: string;
  reason: string;
  section?: string;
  keywords?: string[];
};

type ApiResult = {
  match_score: number;
  suggestions: Suggestion[];
  latex_bullets: string[];
  missing_keywords: string[];
};

export default function Results({
  resumeId,
  jobId,
  onBack
}: {
  resumeId: string;
  jobId: string;
  onBack: () => void;
}) {
  const [score, setScore] = useState<number | null>(null);
  const [suggestions, setSuggestions] = useState<Suggestion[]>([]);
  const [latex, setLatex] = useState<string[]>([]);
  const [missing, setMissing] = useState<string[]>([]);
  const [status, setStatus] = useState("Analyzing...");

  useEffect(() => {
    async function run() {
      try {
        const result: ApiResult = await analyze(resumeId, jobId);

        setScore(result.match_score);
        setSuggestions(result.suggestions ?? []);
        setLatex(result.latex_bullets ?? []);
        setMissing(result.missing_keywords ?? []);
        setStatus("Done");
      } catch (err: any) {
        setStatus("Error while analyzing");
        console.error(err);
      }
    }

    run();
  }, [resumeId, jobId]);

  return (
    <div>
      <h2>3) Results</h2>
      <button onClick={onBack}>Back</button>

      <p style={{ marginTop: 12 }}>{status}</p>

      {score !== null && (
        <p>
          <b>Match score:</b> {score}/100
        </p>
      )}

      {missing.length > 0 && (
        <div style={{ margin: "12px 0" }}>
          <b>Missing keywords:</b> {missing.join(", ")}
        </div>
      )}

      {/* Suggested bullets */}
      <div style={{ display: "grid", gap: 12 }}>
        {suggestions.map((s, idx) => (
          <div
            key={idx}
            style={{
              border: "1px solid #ddd",
              padding: 12,
              borderRadius: 8
            }}
          >
            <div style={{ fontWeight: 600 }}>
              {s.section ? `[${s.section}] ` : ""}
              {s.bullet}
            </div>

            <div style={{ marginTop: 8, color: "#444" }}>
              {s.reason}
            </div>

            {s.keywords?.length ? (
              <div style={{ marginTop: 8, fontSize: 13, color: "#666" }}>
                Keywords: {s.keywords.join(", ")}
              </div>
            ) : null}
          </div>
        ))}
      </div>

      {/* ✅ LaTeX output */}
      {latex.length > 0 && (
        <div style={{ marginTop: 32 }}>
          <h3>LaTeX Resume Bullets</h3>

          <pre
            style={{
              background: "#f6f6f6",
              padding: 16,
              borderRadius: 6,
              overflowX: "auto",
              fontSize: 14
            }}
          >
{latex.join("\n")}
          </pre>

          <button
            style={{ marginTop: 10 }}
            onClick={() => navigator.clipboard.writeText(latex.join("\n"))}
          >
            Copy LaTeX
          </button>
        </div>
      )}
    </div>
  );
}
