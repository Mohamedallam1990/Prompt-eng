import React from 'react';

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  error?: string;
}

export const Input = React.forwardRef<HTMLInputElement, InputProps>(
  ({ className = '', label, error, id, ...props }, ref) => {
    const inputId = id || label?.toLowerCase().replace(/\s+/g, '-');

    return (
      <div className="w-full">
        {label && (
          <label
            htmlFor={inputId}
            className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1"
          >
            {label}
          </label>
        )}
        <input
          id={inputId}
          className={`
            block w-full rounded-md border-gray-300 dark:border-gray-600
            shadow-sm focus:border-primary-500 focus:ring-primary-500
            dark:bg-gray-700 dark:text-gray-100
            dark:placeholder-gray-400 dark:focus:border-primary-500
            dark:focus:ring-primary-500 sm:text-sm
            disabled:cursor-not-allowed disabled:opacity-50
            ${error ? 'border-red-500 dark:border-red-500' : ''}
            ${className}
          `}
          ref={ref}
          aria-invalid={error ? 'true' : 'false'}
          aria-describedby={error ? `${inputId}-error` : undefined}
          {...props}
        />
        {error && (
          <p
            className="mt-1 text-sm text-red-600 dark:text-red-400"
            id={`${inputId}-error`}
          >
            {error}
          </p>
        )}
      </div>
    );
  }
);

Input.displayName = 'Input';
