import React from 'react'
import Dashboard from '../components/Dashboard'

export default function DashboardPage() {
  return (
    <div className="max-w-6xl mx-auto px-4 py-6">
      <h2 className="text-xl font-semibold text-medblue-900 mb-4">
        Processing Dashboard
      </h2>
      <Dashboard />
    </div>
  )
}
