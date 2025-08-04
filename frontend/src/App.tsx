import { useState } from "react";
import PasswordForm from "./components/PasswordForm";
import PasswordDisplay from "./components/PasswordDisplay";

function App() {
  const [password, setPassword] = useState<string>("");

  return (
    <div className="flex flex-col items-center justify-center min-h-screen p-8 bg-gray-50">
      <h1 className="text-2xl font-bold mb-4">🔐 Quantum Password Generator</h1>
      <PasswordForm setPassword={setPassword} />
      {password && <PasswordDisplay password={password} />}
    </div>
  );
}

export default App;
