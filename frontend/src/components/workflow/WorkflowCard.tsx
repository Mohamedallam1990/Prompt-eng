import React from 'react';
import Link from 'next/link';
import { 
  ClockIcon, 
  StarIcon,
  ChartBarIcon,
  PlayIcon,
  PencilIcon,
  TrashIcon,
  DocumentDuplicateIcon,
  ArrowPathIcon,
} from '@heroicons/react/24/outline';
import { StarIcon as StarIconSolid } from '@heroicons/react/24/solid';

export interface WorkflowCardProps {
  id: string;
  name: string;
  description: string;
  category: string;
  lastModified: string;
  isActive: boolean;
  isFavorite: boolean;
  runs: number;
  successRate: number;
  onToggleFavorite: (id: string) => void;
  onDuplicate: (id: string) => void;
  onDelete: (id: string) => void;
  onRun: (id: string) => void;
}

export default function WorkflowCard({
  id,
  name,
  description,
  category,
  lastModified,
  isActive,
  isFavorite,
  runs,
  successRate,
  onToggleFavorite,
  onDuplicate,
  onDelete,
  onRun,
}: WorkflowCardProps) {
  // Get category color
  const getCategoryColor = (category: string) => {
    switch (category.toLowerCase()) {
      case 'customer support':
        return 'bg-blue-100 text-blue-800';
      case 'content generation':
        return 'bg-purple-100 text-purple-800';
      case 'data processing':
        return 'bg-green-100 text-green-800';
      case 'sales & marketing':
        return 'bg-orange-100 text-orange-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  // Format success rate color
  const getSuccessRateColor = (rate: number) => {
    if (rate >= 90) return 'text-green-600';
    if (rate >= 70) return 'text-yellow-600';
    return 'text-red-600';
  };

  return (
    <div className="bg-white overflow-hidden shadow rounded-lg hover:shadow-md transition-shadow duration-300">
      <div className="px-4 py-5 sm:p-6">
        <div className="flex items-start justify-between">
          <div className="flex-1 min-w-0">
            <div className="flex items-center">
              <h3 className="text-lg font-medium text-gray-900 truncate">
                <Link href={`/workflow-designer/${id}`} className="hover:text-primary-600 focus:outline-none">
                  {name}
                </Link>
              </h3>
              <button
                type="button"
                onClick={() => onToggleFavorite(id)}
                className="ml-2 text-gray-400 hover:text-yellow-400 focus:outline-none"
              >
                {isFavorite ? (
                  <StarIconSolid className="h-5 w-5 text-yellow-400" aria-hidden="true" />
                ) : (
                  <StarIcon className="h-5 w-5" aria-hidden="true" />
                )}
                <span className="sr-only">Toggle favorite</span>
              </button>
            </div>
            <p className="mt-1 text-sm text-gray-500 line-clamp-2">{description}</p>
          </div>
          <div className="ml-4 flex-shrink-0">
            <span
              className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getCategoryColor(
                category
              )}`}
            >
              {category}
            </span>
          </div>
        </div>

        <div className="mt-4 flex items-center justify-between text-sm">
          <div className="flex items-center text-gray-500">
            <ClockIcon className="flex-shrink-0 mr-1.5 h-4 w-4" aria-hidden="true" />
            <span>Updated {lastModified}</span>
          </div>
          <div className="flex items-center">
            <span
              className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${isActive ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800'}`}
            >
              {isActive ? 'Active' : 'Inactive'}
            </span>
          </div>
        </div>

        <div className="mt-4 grid grid-cols-2 gap-4">
          <div className="flex items-center">
            <ArrowPathIcon className="flex-shrink-0 mr-1.5 h-4 w-4 text-gray-400" aria-hidden="true" />
            <span className="text-sm text-gray-500">{runs} runs</span>
          </div>
          <div className="flex items-center">
            <ChartBarIcon className="flex-shrink-0 mr-1.5 h-4 w-4 text-gray-400" aria-hidden="true" />
            <span className={`text-sm ${getSuccessRateColor(successRate)}`}>{successRate}% success</span>
          </div>
        </div>
      </div>

      <div className="bg-gray-50 px-4 py-4 sm:px-6 border-t border-gray-200">
        <div className="flex space-x-3">
          <button
            type="button"
            onClick={() => onRun(id)}
            className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded-md shadow-sm text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
          >
            <PlayIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
            Run
          </button>
          <Link
            href={`/workflow-designer/${id}`}
            className="inline-flex items-center px-3 py-1.5 border border-gray-300 shadow-sm text-xs font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
          >
            <PencilIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
            Edit
          </Link>
          <button
            type="button"
            onClick={() => onDuplicate(id)}
            className="inline-flex items-center px-3 py-1.5 border border-gray-300 shadow-sm text-xs font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
          >
            <DocumentDuplicateIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
            Duplicate
          </button>
          <button
            type="button"
            onClick={() => onDelete(id)}
            className="inline-flex items-center px-3 py-1.5 border border-gray-300 shadow-sm text-xs font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
          >
            <TrashIcon className="-ml-0.5 mr-1 h-4 w-4" aria-hidden="true" />
            Delete
          </button>
        </div>
      </div>
    </div>
  );
}