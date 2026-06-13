import React from 'react'
import { Link, useLocation } from 'react-router-dom'

export default function Navbar() {
  const location = useLocation()

  const linkClass = (path) =>
    `px-4 py-2 rounded-md text-sm font-medium transition-colors ${
      location.pathname === path
        ? 'bg-medblue-600 text-white'
        : 'text-medblue-900 hover:bg-medblue-100'
    }`

  return (
    <nav className="bg-white shadow-sm sticky top-0 z-50">
      <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="w-9 h-9 rounded-lg bg-medblue-600 flex items-center justify-center text-white font-bold">
            MV
          </div>
          <div>
            <h1 className="font-bold text-lg text-medblue-900 leading-tight">MedVision AI</h1>
            <p className="text-xs text-gray-500 leading-tight">
              Portable X-ray Enhancement &amp; Screening
            </p>
          </div>
        </div>
        <div className="flex gap-2">
          <Link to="/" className={linkClass('/')}>
            Upload &amp; Analyze
          </Link>
          <Link to="/dashboard" className={linkClass('/dashboard')}>
            Dashboard
          </Link>
        </div>
      </div>
    </nav>
  )
}
