import React from 'react';
import { PlusIcon } from '@heroicons/react/24/outline';

interface EmptyStateProps {
  title: string;
  description: string;
  actionLabel?: string;
  onAction?: () => void;
  icon?: React.ComponentType<{ className?: string }>;
}

export function EmptyState({
  title,
  description,
  actionLabel,
  onAction,
  icon: Icon,
}: EmptyStateProps) {
  return (
    <div className="text-center py-12">
      <div className="rounded-lg p-12">
        <div className="mx-auto h-24 w-24 flex items-center justify-center rounded-full bg-gray-100">
          {Icon ? (
            <Icon className="h-12 w-12 text-gray-400" />
          ) : (
            <PlusIcon className="h-12 w-12 text-gray-400" />
          )}
        </div>
        <h3 className="mt-6 text-xl font-medium text-gray-900">{title}</h3>
        <p className="mt-2 text-sm text-gray-500">{description}</p>
        {actionLabel && onAction && (
          <div className="mt-6">
            <button
              type="button"
              onClick={onAction}
              className="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
            >
              <PlusIcon className="-ml-1 mr-2 h-5 w-5" aria-hidden="true" />
              {actionLabel}
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
