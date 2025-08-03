import React, { useState } from 'react';
import { useRouter } from 'next/router';
import MainLayout from '../../components/layouts/MainLayout';
import WorkflowBuilder from '../../components/workflow/WorkflowBuilder';
import { Node, Edge } from 'react-flow-renderer';
import { ArrowLeftIcon } from '@heroicons/react/24/outline';

interface WorkflowMetadata {
  name: string;
  description: string;
  category: string;
  isActive: boolean;
}

export default function NewWorkflow() {
  const router = useRouter();
  const [isSaving, setIsSaving] = useState(false);

  const handleSave = async (nodes: Node[], edges: Edge[], metadata: WorkflowMetadata) => {
    setIsSaving(true);
    
    try {
      // In a real application, this would be an API call to save the workflow
      console.log('Saving workflow:', { nodes, edges, metadata });
      
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 1000));
      
      // Navigate back to workflows list
      router.push('/workflow-designer');
    } catch (error) {
      console.error('Error saving workflow:', error);
      alert('Failed to save workflow. Please try again.');
    } finally {
      setIsSaving(false);
    }
  };

  return (
    <MainLayout>
      <div className="px-4 py-5 sm:px-6">
        <div className="md:flex md:items-center md:justify-between">
          <div className="min-w-0 flex-1">
            <div className="flex items-center">
              <button
                type="button"
                onClick={() => router.push('/workflow-designer')}
                className="mr-3 text-gray-500 hover:text-gray-700"
              >
                <ArrowLeftIcon className="h-5 w-5" aria-hidden="true" />
              </button>
              <h2 className="text-2xl font-bold leading-7 text-gray-900 sm:truncate sm:text-3xl sm:tracking-tight">
                Create New Workflow
              </h2>
            </div>
            <p className="mt-1 text-sm text-gray-500">
              Design an automated workflow by connecting triggers, AI prompts, conditions, and actions.
            </p>
          </div>
        </div>
      </div>

      <div className="mx-auto px-4 sm:px-6 lg:px-8 py-6">
        <div className="bg-white shadow overflow-hidden sm:rounded-lg">
          <WorkflowBuilder onSave={handleSave} />
        </div>

        {isSaving && (
          <div className="fixed inset-0 bg-gray-500 bg-opacity-75 flex items-center justify-center z-50">
            <div className="bg-white p-6 rounded-lg shadow-xl max-w-md w-full">
              <div className="flex items-center justify-center">
                <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-primary-600" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                <span className="text-gray-700 font-medium">Saving workflow...</span>
              </div>
            </div>
          </div>
        )}
      </div>
    </MainLayout>
  );
}