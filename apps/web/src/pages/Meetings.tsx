import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { apiClient } from '@/lib/apiClient'
import { Plus, Calendar, Clock, MapPin, Users, X } from 'lucide-react'
import { useState } from 'react'
import toast from 'react-hot-toast'

export default function Meetings() {
  const [upcomingFilter, setUpcomingFilter] = useState(true)
  const [showModal, setShowModal] = useState(false)
  const [formData, setFormData] = useState({ title: '', date_time: '', venue: '', agenda_html: '' })
  
  const { data: meetings, isLoading } = useQuery({
    queryKey: ['meetings', upcomingFilter],
    queryFn: () => apiClient.get('/meetings/', { params: { upcoming: upcomingFilter } }),
  })

  const queryClient = useQueryClient()

  const createMutation = useMutation({
    mutationFn: (data: any) => apiClient.post('/meetings/', data),
    onSuccess: () => {
      toast.success('Meeting scheduled')
      queryClient.invalidateQueries({ queryKey: ['meetings'] })
      setShowModal(false)
      setFormData({ title: '', date_time: '', venue: '', agenda_html: '' })
    },
  })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    createMutation.mutate(formData)
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Meetings</h1>
          <p className="mt-2 text-gray-600">Schedule and manage meetings</p>
        </div>
        <button onClick={() => setShowModal(true)} className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700">
          <Plus size={20} className="mr-2" />
          Schedule Meeting
        </button>
      </div>

      {/* Filter */}
      <div className="bg-white rounded-lg shadow p-4">
        <label className="flex items-center gap-2">
          <input
            type="checkbox"
            checked={upcomingFilter}
            onChange={(e) => setUpcomingFilter(e.target.checked)}
            className="w-4 h-4"
          />
          <span className="text-sm">Show upcoming meetings only</span>
        </label>
      </div>

      {/* Meetings List */}
      <div className="space-y-3">
        {isLoading ? (
          <div className="text-center py-12 text-gray-500">Loading...</div>
        ) : meetings?.length === 0 ? (
          <div className="text-center py-12 text-gray-500">No meetings found</div>
        ) : (
          meetings?.map((meeting: any) => (
            <div key={meeting.id} className="bg-white rounded-lg shadow p-4 hover:shadow-md transition-shadow">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <h3 className="font-semibold text-gray-900 mb-2">{meeting.title}</h3>
                  <div className="flex flex-wrap gap-4 text-sm text-gray-600">
                    <div className="flex items-center gap-1">
                      <Calendar size={16} />
                      <span>{new Date(meeting.date_time).toLocaleDateString()}</span>
                    </div>
                    <div className="flex items-center gap-1">
                      <Clock size={16} />
                      <span>{new Date(meeting.date_time).toLocaleTimeString()}</span>
                    </div>
                    {meeting.venue && (
                      <div className="flex items-center gap-1">
                        <MapPin size={16} />
                        <span>{meeting.venue}</span>
                      </div>
                    )}
                  </div>
                </div>
                <span className={`px-2 py-1 text-xs font-semibold rounded-full ${
                  meeting.status === 'scheduled' ? 'bg-blue-100 text-blue-800' :
                  meeting.status === 'completed' ? 'bg-green-100 text-green-800' :
                  'bg-gray-100 text-gray-800'
                }`}>
                  {meeting.status}
                </span>
              </div>
              <div className="mt-4 flex gap-2">
                <button className="px-3 py-1 text-sm bg-primary-600 text-white rounded-md hover:bg-primary-700">
                  View Details
                </button>
                <button className="px-3 py-1 text-sm border border-gray-300 rounded-md hover:bg-gray-50">
                  Record Minutes
                </button>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Schedule Modal */}
      {showModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-2xl">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold">Schedule Meeting</h2>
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
                <label className="block text-sm font-medium mb-1">Date & Time</label>
                <input
                  type="datetime-local"
                  value={formData.date_time}
                  onChange={(e) => setFormData({ ...formData, date_time: e.target.value })}
                  className="w-full px-3 py-2 border rounded-md"
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Venue</label>
                <input
                  type="text"
                  value={formData.venue}
                  onChange={(e) => setFormData({ ...formData, venue: e.target.value })}
                  className="w-full px-3 py-2 border rounded-md"
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Agenda</label>
                <textarea
                  value={formData.agenda_html}
                  onChange={(e) => setFormData({ ...formData, agenda_html: e.target.value })}
                  className="w-full px-3 py-2 border rounded-md"
                  rows={4}
                />
              </div>
              <div className="flex gap-2 justify-end">
                <button type="button" onClick={() => setShowModal(false)} className="px-4 py-2 border rounded-md">Cancel</button>
                <button type="submit" className="px-4 py-2 bg-primary-600 text-white rounded-md">Schedule</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  )
}
