import React from 'react';

interface SkeletonCardProps {
  lines?: number;
  className?: string;
}

export function SkeletonCard({ lines = 3, className = '' }: SkeletonCardProps) {
  return (
    <div className={`animate-pulse bg-white rounded-lg shadow p-4 ${className}`}>
      <div className="h-4 bg-gray-200 rounded w-3/4 mb-4"></div>
      {[...Array(lines)].map((_, i) => (
        <div key={i} className="space-y-3">
          <div className="h-3 bg-gray-200 rounded w-full"></div>
        </div>
      ))}
      <div className="mt-4 flex items-center space-x-2">
        <div className="h-8 w-8 bg-gray-200 rounded-full"></div>
        <div>
          <div className="h-3 bg-gray-200 rounded w-24"></div>
          <div className="mt-1 h-2 bg-gray-200 rounded w-32"></div>
        </div>
      </div>
    </div>
  );
}

export function SkeletonCardGrid({ count = 6 }: { count?: number }) {
  return (
    <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
      {[...Array(count)].map((_, i) => (
        <SkeletonCard key={i} />
      ))}
    </div>
  );
}
