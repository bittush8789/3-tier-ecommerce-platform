import { create } from 'zustand';
import api from './api';

interface User {
  id: number;
  email: string;
  full_name: string;
  is_superuser: boolean;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (token: string, user: User) => void;
  logout: () => void;
  checkAuth: () => Promise<void>;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  token: null,
  isAuthenticated: false,
  login: (token, user) => set({ token, user, isAuthenticated: true }),
  logout: () => {
    set({ token: null, user: null, isAuthenticated: false });
    // Remove token from cookies in a real app
  },
  checkAuth: async () => {
    try {
      // In a real app, verify token and fetch user
      // const response = await api.get('/users/me');
      // set({ user: response.data, isAuthenticated: true });
    } catch (error) {
      set({ token: null, user: null, isAuthenticated: false });
    }
  },
}));
