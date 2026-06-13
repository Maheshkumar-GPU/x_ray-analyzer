/**
 * API Client
 * -----------
 * Thin axios wrapper around the MedVision AI FastAPI backend.
 * Base URL is read from VITE_API_BASE_URL (see .env.example).
 */

import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
})

/**
 * Upload and process up to 20 X-ray images.
 * @param {File[]} files
 * @returns {Promise<{results: Array}>}
 */
export async function enhanceImages(files) {
  const formData = new FormData()
  files.forEach((file) => formData.append('files', file))

  const response = await api.post('/api/enhance', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return response.data
}

/**
 * Get AI assistant explanations for a processed image.
 */
export async function explainResults(imageId, metrics, classification) {
  const response = await api.post('/api/assistant/explain', {
    image_id: imageId,
    metrics,
    classification,
  })
  return response.data
}

/**
 * Get dashboard statistics.
 */
export async function getDashboardStats() {
  const response = await api.get('/api/dashboard')
  return response.data
}

/**
 * Build the URL to download the PDF report for an image.
 */
export function getReportUrl(imageId) {
  return `${API_BASE_URL}/api/report/${imageId}`
}

/**
 * Resolve a relative image URL (returned by the backend) to a full URL.
 */
export function resolveImageUrl(path) {
  if (!path) return ''
  if (path.startsWith('http')) return path
  return `${API_BASE_URL}${path}`
}

export default api
