import React, { useState } from 'react';
import MainLayout from '../../components/layout/MainLayout';
import { 
  PlusIcon, 
  MagnifyingGlassIcon, 
  FunnelIcon,
  DocumentDuplicateIcon,
  StarIcon,
  ClockIcon,
  TrashIcon,
  PencilIcon
} from '@heroicons/react/24/outline';
import Link from 'next/link';

const tabs = [
  { name: 'All Prompts', href: '#', current: true },
  { name: 'Favorites', href: '#', current: false },
  { name: 'Templates', href: '#', current: false },
  { name: 'Shared with me', href: '#', current: false },
];

const promptCategories = [
  { id: 'all', name: 'All Categories' },
  { id: 'customer-support', name: 'Customer Support' },
  { id: 'content-generation', name: 'Content Generation' },
  { id: 'data-analysis', name: 'Data Analysis' },
  { id: 'code-generation', name: 'Code Generation' },
];

const prompts = [
  {
    id: 1,
    name: 'Customer Support Triage',
    description: 'Categorizes support tickets by urgency and department',
    category: 'Customer Support',
    lastModified: '3 hours ago',
    favorite: true,
    performance: 92,
  },
  {
    id: 2,
    name: 'Blog Content Generator',
    description: 'Creates blog post outlines with talking points',
    category: 'Content Generation',
    lastModified: '1 day ago',
    favorite: true,
    performance: 88,
  },
  {
    id: 3,
    name: 'Product Description Creator',
    description: 'Generates compelling product descriptions from features',
    category: 'Content Generation',
    lastModified: '2 days ago',
    favorite: false,
    performance: 85,
  },
  {
    id: 4,
    name: 'Bug Report Analyzer',
    description: 'Extracts key information from bug reports',
    category: 'Customer Support',
    lastModified: '5 days ago',
    favorite: false,
    performance: 78,
  },
  {
    id: 5,
    name: 'Sales Email Template',
    description: 'Personalized outreach emails based on prospect data',
    category: 'Content Generation',
    lastModified: '1 week ago',
    favorite: false,
    performance: 90,
  },
];

function classNames(...classes: string[]) {
  return classes.filter(Boolean).join(' ');
}

export default function PromptStudio() {
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');

  const filteredPrompts = prompts.filter((prompt) => {
    const matchesCategory = selectedCategory === 'all' || prompt.category.toLowerCase() === selectedCategory;
    const matchesSearch = prompt.name.toLowerCase().includes(searchQuery.toLowerCase()) || 
                         prompt.description.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  return (
    <MainLayout title="Prompt Studio | AI Prompt Engineer Pro">
      <div className="space-y-8">
        <div className="sm:flex sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-gray-900">Prompt Studio</h1>
            <p className="mt-2 text-sm text-gray-600">
              Create, manage, and optimize your AI prompts for different use cases.
            </p>
          </div>
          <div className="mt-4 sm:mt-0">
            <Link
              href="/prompt-studio/new"
              className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary-600"
            >
              <PlusIcon className="-ml-0.5 mr-1.5 h-5 w-5" aria-hidden="true" />
              New Prompt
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
              placeholder="Search prompts"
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
              {promptCategories.map((category) => (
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

        {/* Prompt List */}
        <div className="overflow-hidden bg-white shadow sm:rounded-md">
          <ul role="list" className="divide-y divide-gray-200">
            {filteredPrompts.map((prompt) => (
              <li key={prompt.id}>
                <div className="px-4 py-4 sm:px-6 hover:bg-gray-50">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center">
                      <div className="flex-shrink-0 text-primary-600">
                        <DocumentDuplicateIcon className="h-6 w-6" aria-hidden="true" />
                      </div>
                      <div className="ml-4">
                        <Link
                          href={`/prompt-studio/${prompt.id}`}
                          className="font-medium text-primary-600 hover:text-primary-500"
                        >
                          {prompt.name}
                        </Link>
                        <p className="text-sm text-gray-500">{prompt.description}</p>
                      </div>
                    </div>
                    <div className="flex items-center space-x-2">
                      <span className="inline-flex items-center rounded-md bg-green-50 px-2 py-1 text-xs font-medium text-green-700">
                        {prompt.performance}% accuracy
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
                          prompt.favorite ? 'text-yellow-400 hover:text-yellow-500' : 'text-gray-400 hover:text-gray-500',
                          'rounded-full p-1'
                        )}
                      >
                        <StarIcon className="h-5 w-5" aria-hidden="true" />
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
                        {prompt.category}
                      </p>
                    </div>
                    <div className="mt-2 flex items-center text-sm text-gray-500 sm:mt-0">
                      <ClockIcon className="mr-1.5 h-5 w-5 flex-shrink-0 text-gray-400" aria-hidden="true" />
                      <p>
                        Updated <time dateTime="2020-01-07">{prompt.lastModified}</time>
                      </p>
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