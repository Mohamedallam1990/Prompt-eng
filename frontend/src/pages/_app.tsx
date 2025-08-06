import React from 'react';
import type { AppProps } from 'next/app';
import { ErrorBoundary } from '../components/common/ErrorBoundary';
import { ThemeProvider } from '../context/ThemeContext';
import '../styles/globals.css';

// Initialize theme from localStorage or system preference
if (typeof window !== 'undefined') {
  const root = window.document.documentElement;
  const initialTheme = localStorage.getItem('theme') || 'light';
  root.classList.remove('light', 'dark');
  root.classList.add(initialTheme);
}

export default function App({ Component, pageProps }: AppProps) {
  return (
    <ErrorBoundary>
      <ThemeProvider>
        <Component {...pageProps} />
      </ThemeProvider>
    </ErrorBoundary>
  );
}
