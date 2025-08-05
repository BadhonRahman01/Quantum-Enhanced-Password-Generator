import { useState } from "react";
import { generatePassword} from "../api/passwordApi";
// import type { PasswordResponse } from "../api/passwordApi";

interface PasswordFormProps {
  setPassword: (password: string) => void;
}

export default function PasswordForm({ setPassword }: PasswordFormProps) {
  const [length, setLength] = useState<number>(16);
  const [mode, setMode] = useState<string>("quantum");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const data = await generatePassword(length, mode);
    console.log("API Response:", data);  // 👈 log full response
    setPassword(data.password);
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <label>
        Length:
        <input
          type="number"
          value={length}
          min={8}
          max={32}
          onChange={(e) => setLength(Number(e.target.value))}
          className="ml-2 border p-1"
        />
      </label>
      <label>
        Mode:
        <select value={mode} onChange={(e) => setMode(e.target.value)} className="ml-2 border p-1">
          <option value="quantum">Quantum</option>
          <option value="classical">Classical</option>
        </select>
      </label>
      <button type="submit" className="px-4 py-2 bg-blue-500 text-white rounded">
        Generate
      </button>
    </form>
  );
}
