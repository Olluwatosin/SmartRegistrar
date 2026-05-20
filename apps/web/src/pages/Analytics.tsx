import { useQuery } from '@tanstack/react-query'
import { apiClient } from '@/lib/apiClient'
import { BarChart3, TrendingUp, Calendar, FileText } from 'lucide-react'

export default function Analytics() {
  const { data: stats, isLoading } = useQuery({
    queryKey: ['analytics-summary'],
    queryFn: () => apiClient.get('/analytics/summary'),
  })

  const cards = [
    { 
      title: 'Total Students', 
      value: stats?.total_students || 0, 
      icon: BarChart3, 
      color: 'bg-blue-500',
      trend: '+12%'
    },
    { 
      title: 'Active Staff', 
      value: stats?.total_staff || 0, 
      icon: TrendingUp, 
      color: 'bg-green-500',
      trend: '+5%'
    },
    { 
      title: 'Pending Approvals', 
      value: stats?.pending_documents || 0, 
      icon: FileText, 
      color: 'bg-yellow-500',
      trend: '-3%'
    },
    { 
      title: 'Upcoming Meetings', 
      value: stats?.upcoming_meetings || 0, 
      icon: Calendar, 
      color: 'bg-purple-500',
      trend: '+2'
    },
  ]

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Analytics</h1>
        <p className="mt-2 text-gray-600">Dashboard insights and metrics</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {cards.map((card) => {
          const Icon = card.icon
          return (
            <div key={card.title} className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <div className={`${card.color} p-3 rounded-lg text-white`}>
                  <Icon size={24} />
                </div>
                <span className="text-xs font-semibold text-green-600">{card.trend}</span>
              </div>
              <p className="text-sm font-medium text-gray-600">{card.title}</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {isLoading ? '...' : card.value}
              </p>
            </div>
          )
        })}
      </div>

      {/* Charts Placeholder */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Documents by Status</h2>
          <div className="h-64 flex items-center justify-center text-gray-500">
            Chart placeholder
          </div>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Approval Timeline</h2>
          <div className="h-64 flex items-center justify-center text-gray-500">
            Chart placeholder
          </div>
        </div>
      </div>

      {/* Recent Activity */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Recent Activity</h2>
        <div className="space-y-3">
          {[
            { action: 'Document issued', user: 'Registrar', time: '2 hours ago' },
            { action: 'Transcript approved', user: 'Exams Officer', time: '5 hours ago' },
            { action: 'Meeting scheduled', user: 'Secretary', time: '1 day ago' },
          ].map((item, idx) => (
            <div key={idx} className="flex items-center gap-3 pb-3 border-b border-gray-200 last:border-0">
              <div className="w-2 h-2 bg-primary-600 rounded-full"></div>
              <div className="flex-1">
                <p className="text-sm text-gray-900">{item.action}</p>
                <p className="text-xs text-gray-500">by {item.user} • {item.time}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
