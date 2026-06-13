import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Home from './pages/Home'
import DashboardPage from './pages/DashboardPage'

export default function App() {
  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />

      <main className="flex-1">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/dashboard" element={<DashboardPage />} />
        </Routes>
      </main>

      <footer className="bg-white border-t border-gray-100 py-4">
        <div className="max-w-6xl mx-auto px-4">
          <p className="text-xs text-center text-gray-400">
            ⚠ This tool is for screening assistance only and is not a medical
            diagnosis system. MedVision AI &copy; {new Date().getFullYear()}.
          </p>
        </div>
      </footer>
    </div>
  )
}
