import axios from "axios";

const API_BASE = "http://127.0.0.1:8000";

export interface PasswordResponse {
  mode: string;
  password: string;
}

export const generatePassword = async (length: number, mode: string): Promise<PasswordResponse> => {
  const response = await axios.get<PasswordResponse>(`${API_BASE}/password/generate`, {
    params: { length, mode }
  });
  return response.data;
};