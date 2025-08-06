import React from 'react';

interface CheckboxOption {
  label: string;
  value: string;
  description?: string;
}

interface CheckboxGroupProps {
  options: CheckboxOption[];
  selected: string[];
  onChange: (value: string, checked: boolean) => void;
  legend?: string;
  error?: string;
  className?: string;
}

export const CheckboxGroup: React.FC<CheckboxGroupProps> = ({
  options,
  selected,
  onChange,
  legend,
  error,
  className = '',
  ...props
}) => (
  <fieldset className={`space-y-2 ${className}`} {...props}>
    {legend && (
      <legend className="text-sm font-medium text-gray-700 dark:text-gray-200">
        {legend}
      </legend>
    )}
    <div className="space-y-3">
      {options.map((opt) => {
        const isChecked = selected.includes(opt.value);
        return (
          <label
            key={opt.value}
            className="relative flex items-start py-0.5 cursor-pointer group"
          >
            <div className="flex items-center h-5">
              <input
                type="checkbox"
                value={opt.value}
                checked={isChecked}
                onChange={(e) => onChange(opt.value, e.target.checked)}
                className="h-4 w-4 rounded border-gray-300 text-primary-600 focus:ring-primary-500 
                  dark:border-gray-600 dark:bg-gray-800 dark:checked:bg-primary-600 
                  dark:focus:ring-primary-400 dark:focus:ring-offset-gray-900"
              />
            </div>
            <div className="ml-3 flex flex-col">
              <span className="text-sm font-medium text-gray-900 dark:text-gray-100">
                {opt.label}
              </span>
              {opt.description && (
                <span className="text-sm text-gray-500 dark:text-gray-400">
                  {opt.description}
                </span>
              )}
            </div>
          </label>
        );
      })}
    </div>
    {error && (
      <p className="mt-1 text-sm text-red-600 dark:text-red-400" role="alert">
        {error}
      </p>
    )}
  </fieldset>
);

CheckboxGroup.displayName = 'CheckboxGroup';
