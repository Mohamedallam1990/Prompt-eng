import React, { useState } from 'react';
import MainLayout from '../../components/layouts/MainLayout';
import { 
  ArrowUpIcon, 
  ArrowDownIcon, 
  ChartBarIcon, 
  ClockIcon,
  DocumentTextIcon,
  CpuChipIcon,
  BoltIcon,
  AdjustmentsHorizontalIcon,
  ArrowPathIcon,
  CalendarIcon,
  ChevronDownIcon,
  ArrowTrendingUpIcon,
  ArrowTrendingDownIcon,
} from '@heroicons/react/24/outline';
import Link from 'next/link';

// Mock data for charts
const promptUsageData = [
  { date: 'Jan', count: 120 },
  { date: 'Feb', count: 150 },
  { date: 'Mar', count: 180 },
  { date: 'Apr', count: 220 },
  { date: 'May', count: 300 },
  { date: 'Jun', count: 250 },
  { date: 'Jul', count: 400 },
  { date: 'Aug', count: 450 },
  { date: 'Sep', count: 500 },
  { date: 'Oct', count: 550 },
  { date: 'Nov', count: 600 },
  { date: 'Dec', count: 650 },
];

const workflowRunsData = [
  { date: 'Jan', successful: 80, failed: 20 },
  { date: 'Feb', successful: 100, failed: 15 },
  { date: 'Mar', successful: 130, failed: 25 },
  { date: 'Apr', successful: 170, failed: 30 },
  { date: 'May', successful: 250, failed: 35 },
  { date: 'Jun', successful: 200, failed: 25 },
  { date: 'Jul', successful: 350, failed: 40 },
  { date: 'Aug', successful: 400, failed: 30 },
  { date: 'Sep', successful: 450, failed: 35 },
  { date: 'Oct', successful: 500, failed: 40 },
  { date: 'Nov', successful: 550, failed: 35 },
  { date: 'Dec', successful: 600, failed: 30 },
];

const topPrompts = [
  { id: '1', name: 'Customer Support Response', usage: 1245, successRate: 98.5, avgResponseTime: 0.8, trend: 'up' },
  { id: '2', name: 'Content Summarization', usage: 876, successRate: 97.2, avgResponseTime: 1.2, trend: 'up' },
  { id: '3', name: 'Product Description Generator', usage: 654, successRate: 95.8, avgResponseTime: 1.5, trend: 'down' },
  { id: '4', name: 'Email Subject Line Creator', usage: 543, successRate: 99.1, avgResponseTime: 0.6, trend: 'up' },
  { id: '5', name: 'Code Documentation', usage: 432, successRate: 94.3, avgResponseTime: 2.1, trend: 'down' },
];

const topWorkflows = [
  { id: '1', name: 'Customer Inquiry Processing', runs: 876, successRate: 97.8, avgRunTime: 12.5, trend: 'up' },
  { id: '2', name: 'Content Approval Workflow', runs: 654, successRate: 95.2, avgRunTime: 25.3, trend: 'up' },
  { id: '3', name: 'Support Ticket Triage', runs: 543, successRate: 98.5, avgRunTime: 8.7, trend: 'up' },
  { id: '4', name: 'Lead Qualification', runs: 432, successRate: 92.1, avgRunTime: 15.2, trend: 'down' },
  { id: '5', name: 'Document Processing', runs: 321, successRate: 94.6, avgRunTime: 18.9, trend: 'down' },
];

const stats = [
  { name: 'Total Prompts', value: '156', change: '+12%', changeType: 'increase' },
  { name: 'Total Workflows', value: '38', change: '+5%', changeType: 'increase' },
  { name: 'Prompt Runs (30d)', value: '24,521', change: '+18%', changeType: 'increase' },
  { name: 'Workflow Runs (30d)', value: '3,845', change: '-3%', changeType: 'decrease' },
];

export default function Analytics() {
  const [timeRange, setTimeRange] = useState('30d');
  
  return (
    <MainLayout>
      <div className="px-4 py-5 sm:px-6">
        <div className="md:flex md:items-center md:justify-between">
          <div className="min-w-0 flex-1">
            <h2 className="text-2xl font-bold leading-7 text-gray-900 sm:truncate sm:text-3xl sm:tracking-tight">
              Analytics Dashboard
            </h2>
            <p className="mt-1 text-sm text-gray-500">
              Monitor and optimize your AI prompts and workflows with detailed performance metrics.
            </p>
          </div>
          <div className="mt-4 flex md:mt-0 md:ml-4">
            <div className="relative inline-block text-left">
              <div>
                <button
                  type="button"
                  className="inline-flex items-center rounded-md bg-white px-3 py-2 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
                >
                  <CalendarIcon className="-ml-0.5 mr-1.5 h-5 w-5 text-gray-400" aria-hidden="true" />
                  {timeRange === '7d' ? 'Last 7 days' : timeRange === '30d' ? 'Last 30 days' : timeRange === '90d' ? 'Last 90 days' : 'Last 12 months'}
                  <ChevronDownIcon className="ml-2 -mr-1 h-5 w-5 text-gray-400" aria-hidden="true" />
                </button>
              </div>
            </div>
            <button
              type="button"
              className="ml-3 inline-flex items-center rounded-md bg-white px-3 py-2 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
            >
              <ArrowPathIcon className="-ml-0.5 mr-1.5 h-5 w-5 text-gray-400" aria-hidden="true" />
              Refresh
            </button>
          </div>
        </div>
      </div>

      <div className="mx-auto px-4 sm:px-6 lg:px-8">
        {/* Stats */}
        <dl className="mt-5 grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
          {stats.map((stat) => (
            <div
              key={stat.name}
              className="relative overflow-hidden rounded-lg bg-white px-4 pt-5 pb-12 shadow sm:px-6 sm:pt-6"
            >
              <dt>
                <div className="absolute rounded-md bg-primary-500 p-3">
                  {stat.name.includes('Prompt') ? (
                    <DocumentTextIcon className="h-6 w-6 text-white" aria-hidden="true" />
                  ) : (
                    <CpuChipIcon className="h-6 w-6 text-white" aria-hidden="true" />
                  )}
                </div>
                <p className="ml-16 truncate text-sm font-medium text-gray-500">{stat.name}</p>
              </dt>
              <dd className="ml-16 flex items-baseline pb-6 sm:pb-7">
                <p className="text-2xl font-semibold text-gray-900">{stat.value}</p>
                <p
                  className={`ml-2 flex items-baseline text-sm font-semibold ${stat.changeType === 'increase' ? 'text-green-600' : 'text-red-600'}`}
                >
                  {stat.changeType === 'increase' ? (
                    <ArrowUpIcon className="h-5 w-5 flex-shrink-0 self-center text-green-500" aria-hidden="true" />
                  ) : (
                    <ArrowDownIcon className="h-5 w-5 flex-shrink-0 self-center text-red-500" aria-hidden="true" />
                  )}
                  <span className="sr-only">
                    {stat.changeType === 'increase' ? 'Increased' : 'Decreased'} by
                  </span>
                  {stat.change}
                </p>
                <div className="absolute inset-x-0 bottom-0 bg-gray-50 px-4 py-4 sm:px-6">
                  <div className="text-sm">
                    <Link href="#" className="font-medium text-primary-600 hover:text-primary-500">
                      View details
                    </Link>
                  </div>
                </div>
              </dd>
            </div>
          ))}
        </dl>

        {/* Charts */}
        <div className="mt-8 grid grid-cols-1 gap-6 lg:grid-cols-2">
          {/* Prompt Usage Chart */}
          <div className="bg-white rounded-lg shadow overflow-hidden">
            <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
              <div className="flex items-center justify-between">
                <h3 className="text-lg font-medium leading-6 text-gray-900">Prompt Usage</h3>
                <div className="flex items-center space-x-3">
                  <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                    <ArrowTrendingUpIcon className="-ml-0.5 mr-1 h-3 w-3" aria-hidden="true" />
                    18% increase
                  </span>
                </div>
              </div>
              <p className="mt-1 text-sm text-gray-500">Total number of prompt executions over time</p>
            </div>
            <div className="px-4 py-5 sm:p-6">
              {/* This would be a real chart in a production app */}
              <div className="h-64 bg-gray-50 rounded-md flex items-center justify-center">
                <div className="w-full px-8">
                  <div className="flex items-end justify-between h-48">
                    {promptUsageData.map((item, index) => (
                      <div key={index} className="w-6 mx-1 flex flex-col items-center">
                        <div 
                          className="bg-primary-500 rounded-t-sm" 
                          style={{ height: `${(item.count / 650) * 100}%`, width: '100%' }}
                        />
                        <div className="text-xs text-gray-500 mt-1">{item.date}</div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Workflow Runs Chart */}
          <div className="bg-white rounded-lg shadow overflow-hidden">
            <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
              <div className="flex items-center justify-between">
                <h3 className="text-lg font-medium leading-6 text-gray-900">Workflow Runs</h3>
                <div className="flex items-center space-x-3">
                  <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                    <ArrowTrendingUpIcon className="-ml-0.5 mr-1 h-3 w-3" aria-hidden="true" />
                    12% increase
                  </span>
                </div>
              </div>
              <p className="mt-1 text-sm text-gray-500">Successful vs. failed workflow executions</p>
            </div>
            <div className="px-4 py-5 sm:p-6">
              {/* This would be a real chart in a production app */}
              <div className="h-64 bg-gray-50 rounded-md flex items-center justify-center">
                <div className="w-full px-8">
                  <div className="flex items-end justify-between h-48">
                    {workflowRunsData.map((item, index) => (
                      <div key={index} className="w-6 mx-1 flex flex-col items-center">
                        <div 
                          className="bg-red-500 rounded-t-sm" 
                          style={{ height: `${(item.failed / 650) * 100}%`, width: '100%' }}
                        />
                        <div 
                          className="bg-green-500 rounded-t-sm" 
                          style={{ height: `${(item.successful / 650) * 100}%`, width: '100%' }}
                        />
                        <div className="text-xs text-gray-500 mt-1">{item.date}</div>
                      </div>
                    ))}
                  </div>
                  <div className="flex justify-center mt-4 space-x-6">
                    <div className="flex items-center">
                      <div className="w-3 h-3 bg-green-500 rounded-sm mr-1"></div>
                      <span className="text-xs text-gray-500">Successful</span>
                    </div>
                    <div className="flex items-center">
                      <div className="w-3 h-3 bg-red-500 rounded-sm mr-1"></div>
                      <span className="text-xs text-gray-500">Failed</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Top Performers */}
        <div className="mt-8 grid grid-cols-1 gap-6 lg:grid-cols-2">
          {/* Top Prompts */}
          <div className="bg-white rounded-lg shadow overflow-hidden">
            <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
              <h3 className="text-lg font-medium leading-6 text-gray-900">Top Performing Prompts</h3>
              <p className="mt-1 text-sm text-gray-500">Prompts with the highest usage and success rates</p>
            </div>
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Prompt Name
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Usage
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Success Rate
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Avg. Response Time
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Trend
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {topPrompts.map((prompt) => (
                    <tr key={prompt.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                        <Link href={`/prompt-studio/${prompt.id}`} className="hover:text-primary-600">
                          {prompt.name}
                        </Link>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {prompt.usage.toLocaleString()}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        <span className={prompt.successRate >= 95 ? 'text-green-600' : 'text-yellow-600'}>
                          {prompt.successRate}%
                        </span>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {prompt.avgResponseTime}s
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {prompt.trend === 'up' ? (
                          <ArrowTrendingUpIcon className="h-5 w-5 text-green-500" aria-hidden="true" />
                        ) : (
                          <ArrowTrendingDownIcon className="h-5 w-5 text-red-500" aria-hidden="true" />
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <div className="bg-gray-50 px-4 py-3 border-t border-gray-200 sm:px-6">
              <div className="flex items-center justify-between">
                <div className="text-sm">
                  <Link href="/analytics/prompts" className="font-medium text-primary-600 hover:text-primary-500">
                    View all prompts
                  </Link>
                </div>
                <div>
                  <button
                    type="button"
                    className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded-md text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                  >
                    <AdjustmentsHorizontalIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
                    Optimize All
                  </button>
                </div>
              </div>
            </div>
          </div>

          {/* Top Workflows */}
          <div className="bg-white rounded-lg shadow overflow-hidden">
            <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
              <h3 className="text-lg font-medium leading-6 text-gray-900">Top Performing Workflows</h3>
              <p className="mt-1 text-sm text-gray-500">Workflows with the highest execution counts and success rates</p>
            </div>
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Workflow Name
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Runs
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Success Rate
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Avg. Run Time
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Trend
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {topWorkflows.map((workflow) => (
                    <tr key={workflow.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                        <Link href={`/workflow-designer/${workflow.id}`} className="hover:text-primary-600">
                          {workflow.name}
                        </Link>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {workflow.runs.toLocaleString()}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        <span className={workflow.successRate >= 95 ? 'text-green-600' : 'text-yellow-600'}>
                          {workflow.successRate}%
                        </span>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {workflow.avgRunTime}s
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {workflow.trend === 'up' ? (
                          <ArrowTrendingUpIcon className="h-5 w-5 text-green-500" aria-hidden="true" />
                        ) : (
                          <ArrowTrendingDownIcon className="h-5 w-5 text-red-500" aria-hidden="true" />
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <div className="bg-gray-50 px-4 py-3 border-t border-gray-200 sm:px-6">
              <div className="flex items-center justify-between">
                <div className="text-sm">
                  <Link href="/analytics/workflows" className="font-medium text-primary-600 hover:text-primary-500">
                    View all workflows
                  </Link>
                </div>
                <div>
                  <button
                    type="button"
                    className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded-md text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                  >
                    <AdjustmentsHorizontalIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
                    Optimize All
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Optimization Suggestions */}
        <div className="mt-8 bg-white rounded-lg shadow overflow-hidden">
          <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
            <div className="flex items-center justify-between">
              <h3 className="text-lg font-medium leading-6 text-gray-900">AI-Powered Optimization Suggestions</h3>
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                <BoltIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
                3 New Suggestions
              </span>
            </div>
            <p className="mt-1 text-sm text-gray-500">Automatically generated suggestions to improve your prompts and workflows</p>
          </div>
          <div className="px-4 py-5 sm:p-6">
            <ul className="divide-y divide-gray-200">
              {[
                {
                  id: 1,
                  title: 'Optimize "Customer Support Response" prompt',
                  description: 'Adding more context variables could improve response quality by 15%',
                  impact: 'High',
                  type: 'Prompt',
                },
                {
                  id: 2,
                  title: 'Simplify "Lead Qualification" workflow',
                  description: 'Reducing decision points from 8 to 5 could improve success rate by 7%',
                  impact: 'Medium',
                  type: 'Workflow',
                },
                {
                  id: 3,
                  title: 'Adjust temperature for "Content Summarization" prompt',
                  description: 'Lowering temperature from 0.8 to 0.5 could improve consistency',
                  impact: 'Medium',
                  type: 'Prompt',
                },
                {
                  id: 4,
                  title: 'Add error handling to "Document Processing" workflow',
                  description: 'Current failure points suggest adding retry logic could improve reliability',
                  impact: 'High',
                  type: 'Workflow',
                },
              ].map((suggestion) => (
                <li key={suggestion.id} className="py-4">
                  <div className="flex items-start">
                    <div className="flex-shrink-0">
                      {suggestion.type === 'Prompt' ? (
                        <DocumentTextIcon className="h-6 w-6 text-primary-500" aria-hidden="true" />
                      ) : (
                        <CpuChipIcon className="h-6 w-6 text-primary-500" aria-hidden="true" />
                      )}
                    </div>
                    <div className="ml-3 flex-1">
                      <div className="flex items-center justify-between">
                        <h4 className="text-sm font-medium text-gray-900">{suggestion.title}</h4>
                        <span
                          className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${suggestion.impact === 'High' ? 'bg-red-100 text-red-800' : 'bg-yellow-100 text-yellow-800'}`}
                        >
                          {suggestion.impact} Impact
                        </span>
                      </div>
                      <p className="mt-1 text-sm text-gray-500">{suggestion.description}</p>
                      <div className="mt-2">
                        <button
                          type="button"
                          className="inline-flex items-center px-2.5 py-1.5 border border-transparent text-xs font-medium rounded text-primary-700 bg-primary-100 hover:bg-primary-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                        >
                          Apply Suggestion
                        </button>
                      </div>
                    </div>
                  </div>
                </li>
              ))}
            </ul>
          </div>
          <div className="bg-gray-50 px-4 py-3 border-t border-gray-200 sm:px-6">
            <div className="flex items-center justify-between">
              <div className="text-sm">
                <Link href="/analytics/suggestions" className="font-medium text-primary-600 hover:text-primary-500">
                  View all suggestions
                </Link>
              </div>
              <div>
                <button
                  type="button"
                  className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded-md text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                >
                  <BoltIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
                  Apply All High Impact
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </MainLayout>
  );
}