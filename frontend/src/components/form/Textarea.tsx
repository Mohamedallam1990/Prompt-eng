import { cva, type VariantProps } from 'class-variance-authority';
import React from 'react';

const textareaStyles = cva(
  'block w-full rounded-md border px-3 py-2 shadow-sm focus:outline-none focus:ring-2 min-h-[100px] resize-y',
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

export interface TextareaProps
  extends Omit<React.TextareaHTMLAttributes<HTMLTextAreaElement>, 'size'>,
    VariantProps<typeof textareaStyles> {
  label?: string;
  error?: string;
}

export const Textarea = React.forwardRef<HTMLTextAreaElement, TextareaProps>(
  ({ intent, size, className, label, error, id, ...props }, ref) => {
    const textareaId = id || label?.toLowerCase().replace(/\s+/g, '-');

    return (
      <div className="w-full">
        {label && (
          <label
            htmlFor={textareaId}
            className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1"
          >
            {label}
          </label>
        )}
        <textarea
          id={textareaId}
          ref={ref}
          className={textareaStyles({ intent, size, hasError: !!error, className })}
          aria-invalid={error ? 'true' : 'false'}
          aria-describedby={error ? `${textareaId}-error` : undefined}
          {...props}
        />
        {error && (
          <p
            className="mt-1 text-sm text-red-600 dark:text-red-400"
            id={`${textareaId}-error`}
          >
            {error}
          </p>
        )}
      </div>
    );
  }
);

Textarea.displayName = 'Textarea';
