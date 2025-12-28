import React, { useState, ChangeEvent } from "react";
import { uploadResume } from "../api";

type Props = {
  onDone: (id: string) => void;
};

export default function ResumeUpload({ onDone }: Props) {
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState("");

  const handleFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    const selected = e.target.files?.[0] || null;
    setFile(selected);
  };

  async function submit() {
    if (!file) return;

    setStatus("Uploading...");
    try {
      const r = await uploadResume(file);
      setStatus("Uploaded!");
      onDone(r.id);
    } catch (e: any) {
      setStatus(`Error: ${e.message}`);
    }
  }

  return (
    <div>
      <h2>1) Upload resume (PDF/DOCX)</h2>

      <input
        type="file"
        accept=".pdf,.docx"
        onChange={handleFileChange}
      />

      <div style={{ marginTop: 12 }}>
        <button onClick={submit} disabled={!file}>
          Continue
        </button>
      </div>

      <div style={{ marginTop: 12, color: "#555" }}>{status}</div>
    </div>
  );
}
