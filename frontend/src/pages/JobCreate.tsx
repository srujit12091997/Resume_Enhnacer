import React, { useState, ChangeEvent } from "react";
import { createJob } from "../api";

type Props = {
  onDone: (id: string) => void;
  onBack: () => void;
};

export default function JobCreate({ onDone, onBack }: Props) {
  const [title, setTitle] = useState("");
  const [company, setCompany] = useState("");
  const [raw, setRaw] = useState("");
  const [status, setStatus] = useState("");

  const handleTitleChange = (e: ChangeEvent<HTMLInputElement>) => {
    setTitle(e.target.value);
  };

  const handleCompanyChange = (e: ChangeEvent<HTMLInputElement>) => {
    setCompany(e.target.value);
  };

  const handleRawChange = (e: ChangeEvent<HTMLTextAreaElement>) => {
    setRaw(e.target.value);
  };

  async function submit() {
    setStatus("Saving job description...");
    try {
      const j = await createJob(title, company, raw);
      setStatus("Saved!");
      onDone(j.id);
    } catch (e: any) {
      setStatus(`Error: ${e.message}`);
    }
  }

  return (
    <div>
      <h2>2) Paste job description</h2>

      <div style={{ display: "flex", gap: 12 }}>
        <input
          value={title}
          onChange={handleTitleChange}
          placeholder="Job title"
          style={{ flex: 1 }}
        />
        <input
          value={company}
          onChange={handleCompanyChange}
          placeholder="Company"
          style={{ flex: 1 }}
        />
      </div>

      <textarea
        value={raw}
        onChange={handleRawChange}
        placeholder="Paste job description here..."
        style={{ width: "100%", height: 240, marginTop: 12 }}
      />

      <div style={{ marginTop: 12, display: "flex", gap: 8 }}>
        <button onClick={onBack}>Back</button>
        <button onClick={submit} disabled={!raw.trim()}>
          Analyze
        </button>
      </div>

      <div style={{ marginTop: 12, color: "#555" }}>{status}</div>
    </div>
  );
}
