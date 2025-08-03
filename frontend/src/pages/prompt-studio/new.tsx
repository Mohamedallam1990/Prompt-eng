import React, { useState } from 'react';
import MainLayout from '../../components/layout/MainLayout';
import PromptEditor from '../../components/prompt-studio/PromptEditor';
import { ArrowLeftIcon } from '@heroicons/react/24/outline';
import Link from 'next/link';
import { useRouter } from 'next/router';

interface PromptMetadata {
  name: string;
  description: string;
  temperature: number;
  maxTokens: number;
  model: string;
  variables: PromptVariable[];
}

interface PromptVariable {
  name: string;
  description: string;
  defaultValue: string;
}

export default function NewPrompt() {
  const router = useRouter();
  const [isSaving, setIsSaving] = useState(false);

  const handleSavePrompt = (prompt: string, metadata: PromptMetadata) => {
    setIsSaving(true);
    
    // In a real application, this would be an API call to save the prompt
    console.log('Saving prompt:', { prompt, metadata });
    
    // Simulate API call delay
    setTimeout(() => {
      setIsSaving(false);
      // Redirect to the prompt list page after saving
      router.push('/prompt-studio');
    }, 1000);
  };

  return (
    <MainLayout title="Create New Prompt | AI Prompt Engineer Pro">
      <div className="space-y-6">
        <div className="sm:flex sm:items-center sm:justify-between">
          <div className="flex items-center">
            <Link
              href="/prompt-studio"
              className="mr-4 text-gray-400 hover:text-gray-500"
            >
              <ArrowLeftIcon className="h-5 w-5" aria-hidden="true" />
            </Link>
            <div>
              <h1 className="text-2xl font-bold tracking-tight text-gray-900">Create New Prompt</h1>
              <p className="mt-1 text-sm text-gray-600">
                Design a new AI prompt with variables, settings, and test it in real-time.
              </p>
            </div>
          </div>
        </div>

        <PromptEditor onSave={handleSavePrompt} />

        <div className="flex justify-end space-x-4">
          <Link
            href="/prompt-studio"
            className="inline-flex items-center rounded-md bg-white px-3 py-2 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
          >
            Cancel
          </Link>
          <button
            type="button"
            onClick={() => document.getElementById('save-prompt-button')?.click()}
            disabled={isSaving}
            className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary-600 disabled:bg-gray-300 disabled:cursor-not-allowed"
          >
            {isSaving ? 'Saving...' : 'Save Prompt'}
          </button>
        </div>
      </div>
    </MainLayout>
  );
}