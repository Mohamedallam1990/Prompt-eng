import React from 'react';
import Link from 'next/link';
import { Transition } from '@headlessui/react';
import { XMarkIcon } from '@heroicons/react/24/outline';
import { useFocusTrap } from '../../hooks/useFocusTrap';

interface MobileNavProps {
  isOpen: boolean;
  onClose: () => void;
  navigation: Array<{
    name: string;
    href: string;
    icon: React.ComponentType<{ className: string }>;
  }>;
  currentPath: string;
}

export function MobileNav({ isOpen, onClose, navigation, currentPath }: MobileNavProps) {
  const navigationRef = useFocusTrap({
    enabled: isOpen,
    onEscape: onClose,
  });

  return (
    <Transition
      show={isOpen}
      appear
      as="div"
      enter="transition-opacity duration-300"
      enterFrom="opacity-0"
      enterTo="opacity-100"
      leave="transition-opacity duration-200"
      leaveFrom="opacity-100"
      leaveTo="opacity-0"
      className="lg:hidden fixed inset-0 z-40 flex"
      role="dialog"
      aria-modal="true"
      aria-labelledby="mobile-navigation-title"
    >
      {/* Dark overlay */}
      <Transition.Child
        enter="transition-opacity ease-linear duration-300"
        enterFrom="opacity-0"
        enterTo="opacity-100"
        leave="transition-opacity ease-linear duration-300"
        leaveFrom="opacity-100"
        leaveTo="opacity-0"
        className="fixed inset-0 bg-gray-600 bg-opacity-75"
        onClick={onClose}
      />

      {/* Sliding sidebar */}
      <Transition.Child
        enter="transform transition ease-out duration-300"
        enterFrom="-translate-x-full"
        enterTo="translate-x-0"
        leave="transform transition ease-in duration-200"
        leaveFrom="translate-x-0"
        leaveTo="-translate-x-full"
        className="relative flex w-full max-w-xs flex-1 flex-col bg-white dark:bg-gray-800 shadow-xl"
        ref={navigationRef}
      >
        {/* Close button */}
        <div className="absolute top-0 right-0 -mr-12 pt-2">
          <button
            type="button"
            className="ml-1 flex h-10 w-10 items-center justify-center rounded-full focus:outline-none focus:ring-2 focus:ring-inset focus:ring-white"
            onClick={onClose}
          >
            <span className="sr-only">Close sidebar</span>
            <XMarkIcon className="h-6 w-6 text-white" aria-hidden="true" />
          </button>
        </div>

        {/* Navigation */}
        <div className="h-0 flex-1 overflow-y-auto pt-5 pb-4">
          <div className="flex flex-shrink-0 items-center px-4">
            <span className="text-xl font-bold text-gray-900 dark:text-white">Prompt-eng</span>
          </div>
          <nav className="mt-5 space-y-1 px-2">
            {navigation.map((item) => {
              const current = currentPath === item.href;
              return (
                <Link
                  key={item.name}
                  href={item.href}
                  className={`${
                    current
                      ? 'bg-gray-100 dark:bg-gray-900 text-gray-900 dark:text-white'
                      : 'text-gray-600 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700'
                  } group flex items-center rounded-md px-3 py-2 text-base font-medium min-h-[44px]`}
                >
                  <item.icon
                    className={`${
                      current ? 'text-gray-500 dark:text-gray-300' : 'text-gray-400 dark:text-gray-400'
                    } mr-4 h-6 w-6 flex-shrink-0`}
                    aria-hidden="true"
                  />
                  {item.name}
                </Link>
              );
            })}
          </nav>
        </div>

        {/* User section */}
        <div className="flex flex-shrink-0 border-t border-gray-200 dark:border-gray-700 p-4">
          <div className="flex items-center">
            <div className="h-8 w-8 rounded-full bg-gray-50 dark:bg-gray-700 flex items-center justify-center text-gray-700 dark:text-gray-300">
              <span className="text-sm font-medium">AM</span>
            </div>
            <div className="ml-3">
              <p className="text-base font-medium text-gray-700 dark:text-gray-200">Alex Marlowe</p>
              <Link
                href="/settings"
                className="text-sm font-medium text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-300"
              >
                View settings
              </Link>
            </div>
          </div>
        </div>
      </Transition.Child>
    </Transition>
  );
}
