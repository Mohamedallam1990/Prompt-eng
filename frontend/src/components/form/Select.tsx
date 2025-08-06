import { cva, type VariantProps } from 'class-variance-authority';
import React from 'react';

const selectStyles = cva(
  'block w-full rounded-md border px-3 py-2 shadow-sm focus:outline-none focus:ring-2',
  {
    variants: {
      intent: {
        primary: [
          'bg-white text-gray-900 border-gray-300 focus:ring-primary-500',
          'dark:bg-gray-800 dark:text-gray-100 dark:border-gray-600 dark:focus:ring-primary-400',
          'placeholder:text-gray-400 dark:placeholder:text-gray-500',
        ].join(' '),
        secondary: [
          'bg-gray-50 text-gray-700 border-gray-200 focus:ring-indigo-500',
          'dark:bg-gray-700 dark:text-gray-200 dark:border-gray-600 dark:focus:ring-indigo-400',
          'placeholder:text-gray-500 dark:placeholder:text-gray-400',
        ].join(' '),
      },
      size: {
        sm: 'text-sm',
        md: 'text-base',
        lg: 'text-lg',
      },
      hasError: {
        true: [
          'border-red-500 focus:ring-red-500',
          'dark:border-red-400 dark:focus:ring-red-400',
        ].join(' '),
      },
    },
    defaultVariants: {
      intent: 'primary',
      size: 'md',
    },
  }
);

export interface SelectProps
  extends Omit<React.SelectHTMLAttributes<HTMLSelectElement>, 'size'>,
    VariantProps<typeof selectStyles> {
  label?: string;
  error?: string;
}

export const Select = React.forwardRef<HTMLSelectElement, SelectProps>(
  ({ intent, size, className, label, error, id, children, ...props }, ref) => {
    const selectId = id || label?.toLowerCase().replace(/\s+/g, '-');

    return (
      <div className="w-full">
        {label && (
          <label
            htmlFor={selectId}
            className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1"
          >
            {label}
          </label>
        )}
        <select
          id={selectId}
          ref={ref}
          className={selectStyles({ intent, size, hasError: !!error, className })}
          aria-invalid={error ? 'true' : 'false'}
          aria-describedby={error ? `${selectId}-error` : undefined}
          {...props}
        >
          {children}
        </select>
        {error && (
          <p
            className="mt-1 text-sm text-red-600 dark:text-red-400"
            id={`${selectId}-error`}
          >
            {error}
          </p>
        )}
      </div>
    );
  }
);

Select.displayName = 'Select';
