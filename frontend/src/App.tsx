import React, { useState } from "react";
import ResumeUpload from "./pages/ResumeUpload";
import JobCreate from "./pages/JobCreate";
import Results from "./pages/Results";

type Step = "resume" | "job" | "results";

export default function App() {
  const [step, setStep] = useState<Step>("resume");
  const [resumeId, setResumeId] = useState("");
  const [jobId, setJobId] = useState("");

  return (
    <div style={{ maxWidth: 900, margin: "40px auto", fontFamily: "system-ui" }}>
      <h1>Resume Enhancer</h1>
      <p>Upload a resume → paste a job description → get tailored suggestions.</p>

      {step === "resume" && (
        <ResumeUpload
          onDone={(id) => {
            setResumeId(id);
            setStep("job");
          }}
        />
      )}

      {step === "job" && (
        <JobCreate
          onBack={() => setStep("resume")}
          onDone={(id) => {
            setJobId(id);
            setStep("results");
          }}
        />
      )}

      {step === "results" && (
        <Results resumeId={resumeId} jobId={jobId} onBack={() => setStep("job")} />
      )}
    </div>
  );
}
