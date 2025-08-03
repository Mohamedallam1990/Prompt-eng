import React, { useState } from 'react';
import MainLayout from '../../components/layout/MainLayout';
import { 
  PlusIcon, 
  MagnifyingGlassIcon, 
  FunnelIcon,
  FolderIcon,
  StarIcon,
  ClockIcon,
  TrashIcon,
  PencilIcon,
  PlayIcon,
  PauseIcon
} from '@heroicons/react/24/outline';
import Link from 'next/link';

const tabs = [
  { name: 'All Workflows', href: '#', current: true },
  { name: 'Active', href: '#', current: false },
  { name: 'Templates', href: '#', current: false },
  { name: 'Shared with me', href: '#', current: false },
];

const workflowCategories = [
  { id: 'all', name: 'All Categories' },
  { id: 'customer-support', name: 'Customer Support' },
  { id: 'content-generation', name: 'Content Generation' },
  { id: 'data-processing', name: 'Data Processing' },
  { id: 'sales-marketing', name: 'Sales & Marketing' },
];

const workflows = [
  {
    id: 1,
    name: 'Support Ticket Triage',
    description: 'Automatically categorize and route support tickets',
    category: 'Customer Support',
    lastModified: '3 hours ago',
    favorite: true,
    status: 'active',
    runs: 1243,
    successRate: 98,
  },
  {
    id: 2,
    name: 'Blog Content Pipeline',
    description: 'Generate blog outlines, drafts, and schedule publishing',
    category: 'Content Generation',
    lastModified: '1 day ago',
    favorite: true,
    status: 'active',
    runs: 87,
    successRate: 95,
  },
  {
    id: 3,
    name: 'Lead Qualification',
    description: 'Score and qualify sales leads based on engagement data',
    category: 'Sales & Marketing',
    lastModified: '2 days ago',
    favorite: false,
    status: 'inactive',
    runs: 532,
    successRate: 92,
  },
  {
    id: 4,
    name: 'Customer Feedback Analysis',
    description: 'Analyze customer feedback and generate summary reports',
    category: 'Data Processing',
    lastModified: '5 days ago',
    favorite: false,
    status: 'active',
    runs: 328,
    successRate: 97,
  },
  {
    id: 5,
    name: 'Email Campaign Generator',
    description: 'Create personalized email campaigns based on customer segments',
    category: 'Sales & Marketing',
    lastModified: '1 week ago',
    favorite: false,
    status: 'inactive',
    runs: 45,
    successRate: 89,
  },
];

function classNames(...classes: string[]) {
  return classes.filter(Boolean).join(' ');
}

export default function WorkflowDesigner() {
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');

  const filteredWorkflows = workflows.filter((workflow) => {
    const matchesCategory = selectedCategory === 'all' || workflow.category.toLowerCase().includes(selectedCategory);
    const matchesSearch = workflow.name.toLowerCase().includes(searchQuery.toLowerCase()) || 
                         workflow.description.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  return (
    <MainLayout title="Workflow Designer | AI Prompt Engineer Pro">
      <div className="space-y-8">
        <div className="sm:flex sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-gray-900">Workflow Designer</h1>
            <p className="mt-2 text-sm text-gray-600">
              Create and manage automated workflows that connect AI prompts with your business tools.
            </p>
          </div>
          <div className="mt-4 sm:mt-0">
            <Link
              href="/workflow-designer/new"
              className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary-600"
            >
              <PlusIcon className="-ml-0.5 mr-1.5 h-5 w-5" aria-hidden="true" />
              New Workflow
            </Link>
          </div>
        </div>

        {/* Tabs */}
        <div className="border-b border-gray-200">
          <nav className="-mb-px flex space-x-8" aria-label="Tabs">
            {tabs.map((tab) => (
              <a
                key={tab.name}
                href={tab.href}
                className={classNames(
                  tab.current
                    ? 'border-primary-500 text-primary-600'
                    : 'border-transparent text-gray-500 hover:border-gray-300 hover:text-gray-700',
                  'whitespace-nowrap border-b-2 py-4 px-1 text-sm font-medium'
                )}
                aria-current={tab.current ? 'page' : undefined}
              >
                {tab.name}
              </a>
            ))}
          </nav>
        </div>

        {/* Filters */}
        <div className="flex flex-col sm:flex-row space-y-4 sm:space-y-0 sm:space-x-4">
          <div className="relative flex-grow max-w-lg">
            <div className="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3">
              <MagnifyingGlassIcon className="h-5 w-5 text-gray-400" aria-hidden="true" />
            </div>
            <input
              type="text"
              name="search"
              id="search"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="block w-full rounded-md border-0 py-1.5 pl-10 text-gray-900 ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-primary-600 sm:text-sm sm:leading-6"
              placeholder="Search workflows"
            />
          </div>
          <div className="flex-shrink-0">
            <select
              id="category"
              name="category"
              value={selectedCategory}
              onChange={(e) => setSelectedCategory(e.target.value)}
              className="block w-full rounded-md border-0 py-1.5 pl-3 pr-10 text-gray-900 ring-1 ring-inset ring-gray-300 focus:ring-2 focus:ring-inset focus:ring-primary-600 sm:text-sm sm:leading-6"
            >
              {workflowCategories.map((category) => (
                <option key={category.id} value={category.id}>
                  {category.name}
                </option>
              ))}
            </select>
          </div>
          <button
            type="button"
            className="inline-flex items-center rounded-md bg-white px-3 py-2 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
          >
            <FunnelIcon className="-ml-0.5 mr-1.5 h-5 w-5 text-gray-400" aria-hidden="true" />
            More filters
          </button>
        </div>

        {/* Workflow List */}
        <div className="overflow-hidden bg-white shadow sm:rounded-md">
          <ul role="list" className="divide-y divide-gray-200">
            {filteredWorkflows.map((workflow) => (
              <li key={workflow.id}>
                <div className="px-4 py-4 sm:px-6 hover:bg-gray-50">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center">
                      <div className="flex-shrink-0 text-primary-600">
                        <FolderIcon className="h-6 w-6" aria-hidden="true" />
                      </div>
                      <div className="ml-4">
                        <Link
                          href={`/workflow-designer/${workflow.id}`}
                          className="font-medium text-primary-600 hover:text-primary-500"
                        >
                          {workflow.name}
                        </Link>
                        <p className="text-sm text-gray-500">{workflow.description}</p>
                      </div>
                    </div>
                    <div className="flex items-center space-x-2">
                      <span 
                        className={classNames(
                          "inline-flex items-center rounded-md px-2 py-1 text-xs font-medium",
                          workflow.status === 'active' 
                            ? 'bg-green-50 text-green-700' 
                            : 'bg-gray-100 text-gray-600'
                        )}
                      >
                        {workflow.status === 'active' ? 'Active' : 'Inactive'}
                      </span>
                      <button
                        type="button"
                        className="rounded-full p-1 text-gray-400 hover:text-gray-500"
                      >
                        <PencilIcon className="h-5 w-5" aria-hidden="true" />
                      </button>
                      <button
                        type="button"
                        className={classNames(
                          workflow.favorite ? 'text-yellow-400 hover:text-yellow-500' : 'text-gray-400 hover:text-gray-500',
                          'rounded-full p-1'
                        )}
                      >
                        <StarIcon className="h-5 w-5" aria-hidden="true" />
                      </button>
                      <button
                        type="button"
                        className="rounded-full p-1 text-gray-400 hover:text-gray-500"
                      >
                        {workflow.status === 'active' ? (
                          <PauseIcon className="h-5 w-5" aria-hidden="true" />
                        ) : (
                          <PlayIcon className="h-5 w-5" aria-hidden="true" />
                        )}
                      </button>
                      <button
                        type="button"
                        className="rounded-full p-1 text-gray-400 hover:text-gray-500"
                      >
                        <TrashIcon className="h-5 w-5" aria-hidden="true" />
                      </button>
                    </div>
                  </div>
                  <div className="mt-2 sm:flex sm:justify-between">
                    <div className="sm:flex">
                      <p className="flex items-center text-sm text-gray-500">
                        {workflow.category}
                      </p>
                    </div>
                    <div className="mt-2 flex items-center text-sm text-gray-500 sm:mt-0 space-x-4">
                      <div className="flex items-center">
                        <ClockIcon className="mr-1.5 h-5 w-5 flex-shrink-0 text-gray-400" aria-hidden="true" />
                        <p>
                          Updated <time dateTime="2020-01-07">{workflow.lastModified}</time>
                        </p>
                      </div>
                      <div>
                        <span className="font-medium">{workflow.runs}</span> runs
                      </div>
                      <div>
                        <span className="font-medium">{workflow.successRate}%</span> success rate
                      </div>
                    </div>
                  </div>
                </div>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </MainLayout>
  );
}