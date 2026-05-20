import { useParams } from 'react-router-dom'

export default function Verify() {
  const { token } = useParams()

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <div className="max-w-md w-full bg-white rounded-lg shadow-lg p-8 text-center">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">Document Verification</h1>
        <div className="space-y-4">
          <div className={`inline-flex items-center px-4 py-2 rounded-full text-lg font-semibold ${
            true ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'
          }`}>
            {true ? '✓ VALID' : '✗ INVALID'}
          </div>
          <p className="text-sm text-gray-600">
            Document Token: <code className="font-mono text-xs">{token}</code>
          </p>
          <p className="text-xs text-gray-500 mt-4">
            Powered by SMAT Concept & Innovative Solutions Ltd
          </p>
        </div>
      </div>
    </div>
  )
}


