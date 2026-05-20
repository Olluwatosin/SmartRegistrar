import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { apiClient } from '@/lib/apiClient'
import { Plus, Search, Edit, Trash2, Upload, X } from 'lucide-react'
import { useState } from 'react'
import toast from 'react-hot-toast'

export default function Staff() {
  const [searchTerm, setSearchTerm] = useState('')
  const [showForm, setShowForm] = useState(false)
  const [showBulkUpload, setShowBulkUpload] = useState(false)
  
  const { data: staff, isLoading } = useQuery({
    queryKey: ['staff', searchTerm],
    queryFn: () => apiClient.get('/staff/', { params: { search: searchTerm } }),
  })

  const queryClient = useQueryClient()

  const createMutation = useMutation({
    mutationFn: (data: any) => apiClient.post('/staff/', data),
    onSuccess: () => {
      toast.success('Staff member added')
      queryClient.invalidateQueries({ queryKey: ['staff'] })
      setShowForm(false)
    },
  })

  const bulkUploadMutation = useMutation({
    mutationFn: async (file: File) => {
      const formData = new FormData()
      formData.append('file', file)
      return apiClient.post('/staff/bulk-upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
    },
    onSuccess: (data) => {
      toast.success(`Uploaded ${data.created} staff members`)
      if (data.errors?.length > 0) {
        toast.error(`${data.errors.length} errors occurred`)
      }
      queryClient.invalidateQueries({ queryKey: ['staff'] })
      setShowBulkUpload(false)
    },
  })

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) bulkUploadMutation.mutate(file)
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Staff</h1>
          <p className="mt-2 text-gray-600">Manage staff records</p>
        </div>
        <div className="flex gap-2">
          <button
            onClick={() => setShowBulkUpload(true)}
            className="flex items-center px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700"
          >
            <Upload size={20} className="mr-2" />
            Bulk Upload
          </button>
          <button
            onClick={() => setShowForm(true)}
            className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
          >
            <Plus size={20} className="mr-2" />
            Add Staff
          </button>
        </div>
      </div>

      {/* Search */}
      <div className="bg-white rounded-lg shadow p-4">
        <div className="relative">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" size={20} />
          <input
            type="text"
            placeholder="Search by name, staff number, or email..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-md focus:ring-primary-500 focus:border-primary-500"
          />
        </div>
      </div>

      {/* Staff Table */}
      <div className="bg-white rounded-lg shadow overflow-hidden">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Staff No
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Name
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Role
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Department
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Status
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Actions
              </th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {isLoading ? (
              <tr>
                <td colSpan={6} className="px-6 py-4 text-center text-gray-500">
                  Loading...
                </td>
              </tr>
            ) : staff?.length === 0 ? (
              <tr>
                <td colSpan={6} className="px-6 py-4 text-center text-gray-500">
                  No staff found
                </td>
              </tr>
            ) : (
              staff?.map((member: any) => (
                <tr key={member.id}>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                    {member.staff_no}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {member.surname} {member.firstname} {member.othernames || ''}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {member.role_title}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {member.department}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${
                      member.status === 'active' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'
                    }`}>
                      {member.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <div className="flex space-x-2">
                      <button className="text-primary-600 hover:text-primary-900">
                        <Edit size={16} />
                      </button>
                      <button className="text-red-600 hover:text-red-900">
                        <Trash2 size={16} />
                      </button>
                    </div>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      {/* Add Staff Form Modal */}
      {showForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 max-w-md w-full">
            <h2 className="text-xl font-bold mb-4">Add Staff Member</h2>
            <form onSubmit={(e) => {
              e.preventDefault()
              const formData = new FormData(e.target as HTMLFormElement)
              const data = {
                surname: formData.get('surname'),
                firstname: formData.get('firstname'),
                othernames: formData.get('othernames'),
                email: formData.get('email'),
                phone: formData.get('phone'),
                role_title: formData.get('role_title'),
                department: formData.get('department'),
              }
              createMutation.mutate(data)
            }}>
              <div className="space-y-4">
                <input name="surname" placeholder="Surname" className="w-full px-3 py-2 border rounded-md" required />
                <input name="firstname" placeholder="First Name" className="w-full px-3 py-2 border rounded-md" required />
                <input name="othernames" placeholder="Other Names" className="w-full px-3 py-2 border rounded-md" />
                <input name="email" type="email" placeholder="Email" className="w-full px-3 py-2 border rounded-md" />
                <input name="phone" placeholder="Phone" className="w-full px-3 py-2 border rounded-md" />
                <input name="role_title" placeholder="Role Title" className="w-full px-3 py-2 border rounded-md" required />
                <input name="department" placeholder="Department" className="w-full px-3 py-2 border rounded-md" required />
              </div>
              <div className="flex space-x-2 mt-4">
                <button type="submit" className="flex-1 px-4 py-2 bg-primary-600 text-white rounded-md">
                  Add
                </button>
                <button type="button" onClick={() => setShowForm(false)} className="flex-1 px-4 py-2 bg-gray-300 rounded-md">
                  Cancel
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Bulk Upload Modal */}
      {showBulkUpload && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-md">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold">Bulk Upload Staff</h2>
              <button onClick={() => setShowBulkUpload(false)}><X size={20} /></button>
            </div>
            <div className="space-y-4">
              <p className="text-sm text-gray-600">Upload a CSV file with staff data</p>
              <a href="/templates/staff_template.csv" download className="text-sm text-primary-600 hover:underline block">
                Download CSV Template
              </a>
              <input
                type="file"
                accept=".csv"
                onChange={handleFileUpload}
                className="w-full px-3 py-2 border rounded-md"
              />
              {bulkUploadMutation.isPending && <p className="text-sm text-gray-600">Uploading...</p>}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
