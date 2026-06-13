import React, { useEffect, useState } from 'react'
import { getDashboardStats } from '../api/api'

function StatCard({ label, value, accent }) {
  return (
    <div className="bg-white rounded-xl shadow p-5 text-center">
      <p className="text-sm text-gray-500">{label}</p>
      <p className={`text-3xl font-extrabold mt-1 ${accent || 'text-medblue-900'}`}>{value}</p>
    </div>
  )
}

export default function Dashboard() {
  const [stats, setStats] = useState(null)
  const [error, setError] = useState('')

  const loadStats = async () => {
    try {
      const data = await getDashboardStats()
      setStats(data)
    } catch (err) {
      setError('Could not load dashboard statistics.')
    }
  }

  useEffect(() => {
    loadStats()
    const interval = setInterval(loadStats, 5000)
    return () => clearInterval(interval)
  }, [])

  if (error) return <p className="text-red-600">{error}</p>
  if (!stats) return <p className="text-gray-500">Loading dashboard...</p>

  return (
    <div>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
        <StatCard label="Total Images Processed" value={stats.total_images_processed} />
        <StatCard
          label="Avg. Processing Time"
          value={`${stats.average_processing_time_ms.toFixed(1)} ms`}
        />
        <StatCard label="Normal" value={stats.normal_count} accent="text-green-600" />
        <StatCard label="Possible Abnormality" value={stats.abnormal_count} accent="text-red-600" />
      </div>

      <div className="bg-white rounded-xl shadow p-5">
        <h3 className="font-semibold text-medblue-900 mb-3">Classification Distribution</h3>
        {stats.total_images_processed === 0 ? (
          <p className="text-sm text-gray-500">No images processed yet.</p>
        ) : (
          <div className="space-y-2">
            <div>
              <div className="flex justify-between text-sm mb-1">
                <span>Normal</span>
                <span>{stats.normal_count}</span>
              </div>
              <div className="w-full bg-gray-100 rounded-full h-3">
                <div
                  className="bg-green-500 h-3 rounded-full"
                  style={{
                    width: `${(stats.normal_count / stats.total_images_processed) * 100}%`,
                  }}
                />
              </div>
            </div>
            <div>
              <div className="flex justify-between text-sm mb-1">
                <span>Possible Abnormality</span>
                <span>{stats.abnormal_count}</span>
              </div>
              <div className="w-full bg-gray-100 rounded-full h-3">
                <div
                  className="bg-red-500 h-3 rounded-full"
                  style={{
                    width: `${(stats.abnormal_count / stats.total_images_processed) * 100}%`,
                  }}
                />
              </div>
            </div>
            <p className="text-xs text-gray-400 pt-2">
              Average confidence: {(stats.average_confidence * 100).toFixed(1)}%
            </p>
          </div>
        )}
      </div>
    </div>
  )
}
