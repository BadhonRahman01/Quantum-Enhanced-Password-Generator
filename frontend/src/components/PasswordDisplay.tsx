interface PasswordDisplayProps {
  password: string;
}

export default function PasswordDisplay({ password }: PasswordDisplayProps) {
  return (
    <div className="mt-4 p-4 border rounded bg-gray-100">
      <p className="font-mono text-lg">🔑 {password}</p>
    </div>
  );
}
