import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { apiClient } from '@/lib/apiClient'
import { Plus, Search, CheckCircle, Clock, XCircle, Package } from 'lucide-react'
import { useState } from 'react'
import toast from 'react-hot-toast'

export default function Transcripts() {
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('')
  
  const { data: requests, isLoading } = useQuery({
    queryKey: ['transcripts', searchTerm, statusFilter],
    queryFn: () => apiClient.get('/transcripts/requests/', { params: { status: statusFilter } }),
  })

  const queryClient = useQueryClient()

  const approveMutation = useMutation({
    mutationFn: (id: string) => apiClient.post(`/transcripts/requests/${id}/approve`),
    onSuccess: () => {
      toast.success('Transcript approved and issued')
      queryClient.invalidateQueries({ queryKey: ['transcripts'] })
    },
  })

  const statusBadges = {
    submitted: { bg: 'bg-gray-100', text: 'text-gray-800', icon: Clock, label: 'Submitted' },
    in_review: { bg: 'bg-yellow-100', text: 'text-yellow-800', icon: Clock, label: 'In Review' },
    approved: { bg: 'bg-green-100', text: 'text-green-800', icon: CheckCircle, label: 'Approved' },
    issued: { bg: 'bg-blue-100', text: 'text-blue-800', icon: Package, label: 'Issued' },
    dispatched: { bg: 'bg-purple-100', text: 'text-purple-800', icon: CheckCircle, label: 'Dispatched' },
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Transcript Requests</h1>
          <p className="mt-2 text-gray-600">Manage and process transcript requests</p>
        </div>
        <button className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700">
          <Plus size={20} className="mr-2" />
          New Request
        </button>
      </div>

      {/* Filters */}
      <div className="bg-white rounded-lg shadow p-4 flex gap-4">
        <div className="flex-1">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" size={20} />
            <input
              type="text"
              placeholder="Search by student name or tracking number..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-md focus:ring-primary-500 focus:border-primary-500"
            />
          </div>
        </div>
        <select
          value={statusFilter}
          onChange={(e) => setStatusFilter(e.target.value)}
          className="px-4 py-2 border border-gray-300 rounded-md"
        >
          <option value="">All Status</option>
          <option value="submitted">Submitted</option>
          <option value="in_review">In Review</option>
          <option value="approved">Approved</option>
          <option value="issued">Issued</option>
          <option value="dispatched">Dispatched</option>
        </select>
      </div>

      {/* Requests List */}
      <div className="space-y-3">
        {isLoading ? (
          <div className="text-center py-12 text-gray-500">Loading...</div>
        ) : requests?.length === 0 ? (
          <div className="text-center py-12 text-gray-500">No requests found</div>
        ) : (
          requests?.map((request: any) => {
            const status = statusBadges[request.status as keyof typeof statusBadges] || statusBadges.submitted
            const Icon = status.icon
            return (
              <div key={request.id} className="bg-white rounded-lg shadow p-4 hover:shadow-md transition-shadow">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-2">
                      <Icon size={20} />
                      <span className={`px-2 py-1 text-xs font-semibold rounded-full ${status.bg} ${status.text}`}>
                        {status.label}
                      </span>
                    </div>
                    <h3 className="font-semibold text-gray-900">Student: {request.student_id}</h3>
                    {request.tracking_no && (
                      <p className="text-sm text-gray-600 mt-1">Tracking: {request.tracking_no}</p>
                    )}
                    <p className="text-sm text-gray-600 mt-1">Destination: {request.destination_address}</p>
                  </div>
                  <div className="flex gap-2">
                    {request.status === 'in_review' && (
                      <button
                        onClick={() => approveMutation.mutate(request.id)}
                        className="px-3 py-1 text-sm bg-green-600 text-white rounded-md hover:bg-green-700"
                      >
                        Approve & Issue
                      </button>
                    )}
                    {request.status === 'issued' && (
                      <button className="px-3 py-1 text-sm bg-primary-600 text-white rounded-md hover:bg-primary-700">
                        Mark Dispatched
                      </button>
                    )}
                  </div>
                </div>
              </div>
            )
          })
        )}
      </div>
    </div>
  )
}
