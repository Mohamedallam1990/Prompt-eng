import React from 'react';
import MainLayout from '../components/layout/MainLayout';
import { 
  DocumentTextIcon, 
  FolderIcon, 
  BeakerIcon, 
  ChartBarIcon,
  ArrowTrendingUpIcon,
  DocumentDuplicateIcon,
  UserGroupIcon,
  ClockIcon
} from '@heroicons/react/24/outline';
import Link from 'next/link';

const stats = [
  { name: 'Total Prompts', value: '24', icon: DocumentTextIcon, color: 'bg-blue-500' },
  { name: 'Active Workflows', value: '12', icon: FolderIcon, color: 'bg-indigo-500' },
  { name: 'Team Members', value: '8', icon: UserGroupIcon, color: 'bg-purple-500' },
  { name: 'API Calls (30d)', value: '14.2k', icon: ArrowTrendingUpIcon, color: 'bg-green-500' },
];

const quickActions = [
  { name: 'New Prompt', description: 'Create a new AI prompt', href: '/prompt-studio/new', icon: DocumentTextIcon, color: 'text-blue-600' },
  { name: 'New Workflow', description: 'Design an automated workflow', href: '/workflow-designer/new', icon: FolderIcon, color: 'text-indigo-600' },
  { name: 'Training Module', description: 'Learn prompt engineering', href: '/training-center', icon: BeakerIcon, color: 'text-purple-600' },
  { name: 'View Analytics', description: 'Check your performance metrics', href: '/analytics', icon: ChartBarIcon, color: 'text-green-600' },
];

const recentItems = [
  { name: 'Customer Support Triage', type: 'Prompt', updatedAt: '3 hours ago', href: '/prompt-studio/1' },
  { name: 'Blog Content Generator', type: 'Workflow', updatedAt: '1 day ago', href: '/workflow-designer/1' },
  { name: 'Product Description Creator', type: 'Prompt', updatedAt: '2 days ago', href: '/prompt-studio/2' },
  { name: 'Support Ticket Automation', type: 'Workflow', updatedAt: '5 days ago', href: '/workflow-designer/2' },
];

export default function Dashboard() {
  return (
    <MainLayout title="Dashboard | AI Prompt Engineer Pro">
      <div className="space-y-8">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-gray-900">Dashboard</h1>
          <p className="mt-2 text-sm text-gray-600">
            Welcome to AI Prompt Engineer Pro. Here's an overview of your AI prompt engineering activities.
          </p>
        </div>

        {/* Stats */}
        <div>
          <dl className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {stats.map((stat) => (
              <div
                key={stat.name}
                className="relative overflow-hidden rounded-lg bg-white px-4 pb-5 pt-5 shadow sm:px-6 sm:pt-6"
              >
                <dt>
                  <div className={`absolute rounded-md p-3 ${stat.color}`}>
                    <stat.icon className="h-6 w-6 text-white" aria-hidden="true" />
                  </div>
                  <p className="ml-16 truncate text-sm font-medium text-gray-500">{stat.name}</p>
                </dt>
                <dd className="ml-16 flex items-baseline">
                  <p className="text-2xl font-semibold text-gray-900">{stat.value}</p>
                </dd>
              </div>
            ))}
          </dl>
        </div>

        <div className="grid grid-cols-1 gap-8 lg:grid-cols-2">
          {/* Quick Actions */}
          <div className="bg-white shadow rounded-lg overflow-hidden">
            <div className="p-6">
              <h2 className="text-base font-semibold text-gray-900">Quick Actions</h2>
              <div className="mt-6 grid grid-cols-1 gap-5 sm:grid-cols-2">
                {quickActions.map((action) => (
                  <Link
                    key={action.name}
                    href={action.href}
                    className="group relative flex items-center space-x-4 rounded-lg border border-gray-200 p-4 hover:border-gray-300 hover:bg-gray-50"
                  >
                    <div className={`flex-shrink-0 ${action.color}`}>
                      <action.icon className="h-6 w-6" aria-hidden="true" />
                    </div>
                    <div className="min-w-0 flex-1">
                      <p className="text-sm font-medium text-gray-900">{action.name}</p>
                      <p className="text-sm text-gray-500">{action.description}</p>
                    </div>
                  </Link>
                ))}
              </div>
            </div>
          </div>

          {/* Recent Items */}
          <div className="bg-white shadow rounded-lg overflow-hidden">
            <div className="p-6">
              <h2 className="text-base font-semibold text-gray-900">Recent Items</h2>
              <ul role="list" className="mt-6 divide-y divide-gray-200">
                {recentItems.map((item) => (
                  <li key={item.name} className="py-4">
                    <div className="flex items-center space-x-4">
                      <div className="flex-shrink-0">
                        {item.type === 'Prompt' ? (
                          <DocumentDuplicateIcon className="h-6 w-6 text-blue-500" aria-hidden="true" />
                        ) : (
                          <FolderIcon className="h-6 w-6 text-indigo-500" aria-hidden="true" />
                        )}
                      </div>
                      <div className="min-w-0 flex-1">
                        <Link href={item.href} className="hover:text-primary-600">
                          <p className="truncate text-sm font-medium text-gray-900">{item.name}</p>
                        </Link>
                        <p className="truncate text-sm text-gray-500">{item.type}</p>
                      </div>
                      <div className="flex items-center text-sm text-gray-500">
                        <ClockIcon className="mr-1.5 h-4 w-4 flex-shrink-0 text-gray-400" aria-hidden="true" />
                        <p>{item.updatedAt}</p>
                      </div>
                    </div>
                  </li>
                ))}
              </ul>
              <div className="mt-6">
                <Link
                  href="#"
                  className="flex w-full items-center justify-center rounded-md bg-white px-3 py-2 text-sm font-semibold text-primary-600 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
                >
                  View all
                </Link>
              </div>
            </div>
          </div>
        </div>

        {/* Getting Started */}
        <div className="bg-white shadow rounded-lg overflow-hidden">
          <div className="p-6">
            <h2 className="text-base font-semibold text-gray-900">Getting Started</h2>
            <div className="mt-6 grid grid-cols-1 gap-5 sm:grid-cols-3">
              <div className="rounded-lg border border-gray-200 p-5">
                <h3 className="text-sm font-medium text-gray-900">1. Create Your First Prompt</h3>
                <p className="mt-2 text-sm text-gray-500">
                  Design AI prompts optimized for your specific use cases with our intuitive editor.
                </p>
                <div className="mt-4">
                  <Link
                    href="/prompt-studio/new"
                    className="text-sm font-medium text-primary-600 hover:text-primary-500"
                  >
                    Get started →
                  </Link>
                </div>
              </div>
              <div className="rounded-lg border border-gray-200 p-5">
                <h3 className="text-sm font-medium text-gray-900">2. Build a Workflow</h3>
                <p className="mt-2 text-sm text-gray-500">
                  Connect your prompts to business tools and automate repetitive tasks.
                </p>
                <div className="mt-4">
                  <Link
                    href="/workflow-designer/new"
                    className="text-sm font-medium text-primary-600 hover:text-primary-500"
                  >
                    Create workflow →
                  </Link>
                </div>
              </div>
              <div className="rounded-lg border border-gray-200 p-5">
                <h3 className="text-sm font-medium text-gray-900">3. Measure Results</h3>
                <p className="mt-2 text-sm text-gray-500">
                  Track performance metrics and optimize your AI prompts and workflows.
                </p>
                <div className="mt-4">
                  <Link
                    href="/analytics"
                    className="text-sm font-medium text-primary-600 hover:text-primary-500"
                  >
                    View analytics →
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </MainLayout>
  );
}