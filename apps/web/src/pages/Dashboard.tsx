import { useQuery } from '@tanstack/react-query'
import { apiClient } from '@/lib/apiClient'
import { GraduationCap, Users, FileText, Calendar } from 'lucide-react'

export default function Dashboard() {
  const { data: stats, isLoading } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: () => apiClient.get('/analytics/summary/'),
  })

  const cards = [
    { title: 'Total Students', value: stats?.total_students || 0, icon: GraduationCap, color: 'bg-blue-500' },
    { title: 'Total Staff', value: stats?.total_staff || 0, icon: Users, color: 'bg-green-500' },
    { title: 'Pending Documents', value: stats?.pending_documents || 0, icon: FileText, color: 'bg-yellow-500' },
    { title: 'Upcoming Meetings', value: stats?.upcoming_meetings || 0, icon: Calendar, color: 'bg-purple-500' },
  ]

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="mt-2 text-gray-600">Welcome to DROS - Digital Registrar Office System</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {cards.map((card) => {
          const Icon = card.icon
          return (
            <div key={card.title} className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">{card.title}</p>
                  <p className="text-3xl font-bold text-gray-900 mt-2">
                    {isLoading ? '...' : card.value}
                  </p>
                </div>
                <div className={`${card.color} p-3 rounded-lg text-white`}>
                  <Icon size={24} />
                </div>
              </div>
            </div>
          )
        })}
      </div>

      {/* Quick Actions */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Quick Actions</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <a
            href="/documents/new"
            className="p-4 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
          >
            <h3 className="font-medium text-gray-900">Create Document</h3>
            <p className="text-sm text-gray-600 mt-1">Draft a new memo or letter</p>
          </a>
          <a
            href="/meetings/new"
            className="p-4 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
          >
            <h3 className="font-medium text-gray-900">Schedule Meeting</h3>
            <p className="text-sm text-gray-600 mt-1">Create a new meeting</p>
          </a>
          <a
            href="/students/new"
            className="p-4 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
          >
            <h3 className="font-medium text-gray-900">Add Student</h3>
            <p className="text-sm text-gray-600 mt-1">Register a new student</p>
          </a>
        </div>
      </div>

      {/* Recent Activity */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Recent Activity</h2>
        <div className="space-y-3">
          {isLoading ? (
            <p className="text-gray-500">Loading...</p>
          ) : (
            <p className="text-gray-500">No recent activity</p>
          )}
        </div>
      </div>
    </div>
  )
}


