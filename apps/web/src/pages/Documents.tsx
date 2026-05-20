import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { apiClient } from '@/lib/apiClient'
import { Plus, Search, FileText, CheckCircle, Clock, XCircle, X } from 'lucide-react'
import { useState } from 'react'
import toast from 'react-hot-toast'

export default function Documents() {
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('')
  const [showModal, setShowModal] = useState(false)
  const [formData, setFormData] = useState({ title: '', category: 'memo', body_html: '' })
  
  const { data: documents, isLoading } = useQuery({
    queryKey: ['documents', searchTerm, statusFilter],
    queryFn: () => apiClient.get('/documents/', { params: { search: searchTerm, status_filter: statusFilter } }),
  })

  const queryClient = useQueryClient()

  const createMutation = useMutation({
    mutationFn: (data: any) => apiClient.post('/documents/', data),
    onSuccess: () => {
      toast.success('Document created')
      queryClient.invalidateQueries({ queryKey: ['documents'] })
      setShowModal(false)
      setFormData({ title: '', category: 'memo', body_html: '' })
    },
  })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    createMutation.mutate(formData)
  }

  const statusBadges = {
    draft: { bg: 'bg-gray-100', text: 'text-gray-800', icon: FileText, label: 'Draft' },
    review: { bg: 'bg-yellow-100', text: 'text-yellow-800', icon: Clock, label: 'In Review' },
    approved: { bg: 'bg-green-100', text: 'text-green-800', icon: CheckCircle, label: 'Approved' },
    issued: { bg: 'bg-blue-100', text: 'text-blue-800', icon: CheckCircle, label: 'Issued' },
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Documents</h1>
          <p className="mt-2 text-gray-600">Manage memos and official documents</p>
        </div>
        <button onClick={() => setShowModal(true)} className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700">
          <Plus size={20} className="mr-2" />
          Create Document
        </button>
      </div>

      {/* Filters */}
      <div className="bg-white rounded-lg shadow p-4 flex gap-4">
        <div className="flex-1">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" size={20} />
            <input
              type="text"
              placeholder="Search documents..."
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
          <option value="draft">Draft</option>
          <option value="review">In Review</option>
          <option value="approved">Approved</option>
          <option value="issued">Issued</option>
        </select>
      </div>

      {/* Documents List */}
      <div className="space-y-3">
        {isLoading ? (
          <div className="text-center py-12 text-gray-500">Loading...</div>
        ) : documents?.length === 0 ? (
          <div className="text-center py-12 text-gray-500">No documents found</div>
        ) : (
          documents?.map((doc: any) => {
            const status = statusBadges[doc.status as keyof typeof statusBadges] || statusBadges.draft
            const Icon = status.icon
            return (
              <div key={doc.id} className="bg-white rounded-lg shadow p-4 hover:shadow-md transition-shadow">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-2">
                      <Icon size={20} />
                      <span className={`px-2 py-1 text-xs font-semibold rounded-full ${status.bg} ${status.text}`}>
                        {status.label}
                      </span>
                    </div>
                    <h3 className="font-semibold text-gray-900">{doc.title}</h3>
                    {doc.doc_no && (
                      <p className="text-sm text-gray-600 mt-1">Doc No: {doc.doc_no}</p>
                    )}
                  </div>
                  <div className="flex gap-2">
                    {doc.status === 'approved' && (
                      <button className="px-3 py-1 text-sm bg-primary-600 text-white rounded-md hover:bg-primary-700">
                        Issue
                      </button>
                    )}
                    {doc.status === 'review' && (
                      <>
                        <button className="px-3 py-1 text-sm bg-green-600 text-white rounded-md hover:bg-green-700">
                          Approve
                        </button>
                        <button className="px-3 py-1 text-sm bg-red-600 text-white rounded-md hover:bg-red-700">
                          Reject
                        </button>
                      </>
                    )}
                  </div>
                </div>
              </div>
            )
          })
        )}
      </div>

      {/* Create Modal */}
      {showModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-2xl">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold">Create Document</h2>
              <button onClick={() => setShowModal(false)}><X size={20} /></button>
            </div>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Title</label>
                <input
                  type="text"
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  className="w-full px-3 py-2 border rounded-md"
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Category</label>
                <select
                  value={formData.category}
                  onChange={(e) => setFormData({ ...formData, category: e.target.value })}
                  className="w-full px-3 py-2 border rounded-md"
                >
                  <option value="memo">Memo</option>
                  <option value="letter">Letter</option>
                  <option value="notice">Notice</option>
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Content</label>
                <textarea
                  value={formData.body_html}
                  onChange={(e) => setFormData({ ...formData, body_html: e.target.value })}
                  className="w-full px-3 py-2 border rounded-md"
                  rows={6}
                  required
                />
              </div>
              <div className="flex gap-2 justify-end">
                <button type="button" onClick={() => setShowModal(false)} className="px-4 py-2 border rounded-md">Cancel</button>
                <button type="submit" className="px-4 py-2 bg-primary-600 text-white rounded-md">Create</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  )
}
