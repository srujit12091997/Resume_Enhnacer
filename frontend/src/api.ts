const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

export async function uploadResume(file: File) {
  const form = new FormData();
  form.append("file", file);

  const res = await fetch(`${API_BASE}/resume/upload`, { method: "POST", body: form });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export async function createJob(title: string, company: string, raw_text: string) {
  const res = await fetch(`${API_BASE}/job/create`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, company, raw_text })
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export async function analyze(resume_id: string, job_id: string) {
  const res = await fetch(`${API_BASE}/analyze`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ resume_id, job_id })
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}
