import React, { useState } from 'react';
import { Editor } from '@monaco-editor/react';
import { 
  AdjustmentsHorizontalIcon, 
  PlayIcon, 
  DocumentDuplicateIcon,
  ArrowPathIcon,
  BookmarkIcon,
  ShareIcon,
  InformationCircleIcon
} from '@heroicons/react/24/outline';

interface PromptEditorProps {
  initialPrompt?: string;
  onSave?: (prompt: string, metadata: PromptMetadata) => void;
}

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

const models = [
  { id: 'gpt-4', name: 'GPT-4' },
  { id: 'gpt-3.5-turbo', name: 'GPT-3.5 Turbo' },
  { id: 'claude-2', name: 'Claude 2' },
  { id: 'llama-3', name: 'Llama 3' },
];

export default function PromptEditor({ initialPrompt = '', onSave }: PromptEditorProps) {
  const [prompt, setPrompt] = useState(initialPrompt || 'You are an AI assistant specialized in {{domain}}. Your task is to {{task}}. \n\nUser input: {{input}}');
  const [promptName, setPromptName] = useState('New Prompt');
  const [promptDescription, setPromptDescription] = useState('Description of what this prompt does');
  const [temperature, setTemperature] = useState(0.7);
  const [maxTokens, setMaxTokens] = useState(1000);
  const [selectedModel, setSelectedModel] = useState('gpt-4');
  const [variables, setVariables] = useState<PromptVariable[]>([
    { name: 'domain', description: 'Specialization area', defaultValue: 'customer support' },
    { name: 'task', description: 'Specific task to perform', defaultValue: 'categorize support tickets by urgency and department' },
    { name: 'input', description: 'User input to process', defaultValue: '' },
  ]);
  
  const [showSettings, setShowSettings] = useState(false);
  const [aiResponse, setAiResponse] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);
  const [testInput, setTestInput] = useState('I need help with my subscription. I was charged twice this month.');

  const handleSave = () => {
    if (onSave) {
      onSave(prompt, {
        name: promptName,
        description: promptDescription,
        temperature,
        maxTokens,
        model: selectedModel,
        variables,
      });
    }
  };

  const handleAddVariable = () => {
    setVariables([
      ...variables,
      { name: `variable${variables.length + 1}`, description: '', defaultValue: '' },
    ]);
  };

  const handleUpdateVariable = (index: number, field: keyof PromptVariable, value: string) => {
    const updatedVariables = [...variables];
    updatedVariables[index] = { ...updatedVariables[index], [field]: value };
    setVariables(updatedVariables);
  };

  const handleRemoveVariable = (index: number) => {
    setVariables(variables.filter((_, i) => i !== index));
  };

  const handleTestPrompt = () => {
    setIsGenerating(true);
    
    // Replace variables in the prompt
    let processedPrompt = prompt;
    variables.forEach(variable => {
      const regex = new RegExp(`\\{\\{${variable.name}\\}\\}`, 'g');
      const valueToUse = variable.name === 'input' ? testInput : variable.defaultValue;
      processedPrompt = processedPrompt.replace(regex, valueToUse);
    });
    
    // Simulate API call to AI model
    setTimeout(() => {
      // This is a mock response - in a real app, this would come from the AI API
      setAiResponse(
        "This appears to be a billing issue related to a duplicate charge. \n\n" +
        "Category: Billing\n" +
        "Urgency: Medium\n" +
        "Department: Finance\n\n" +
        "Recommended action: Verify the customer's account for duplicate transactions and process a refund if confirmed."
      );
      setIsGenerating(false);
    }, 1500);
  };

  return (
    <div className="bg-white shadow rounded-lg overflow-hidden">
      <div className="p-6 border-b border-gray-200">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between">
          <div className="flex-1">
            <input
              type="text"
              value={promptName}
              onChange={(e) => setPromptName(e.target.value)}
              className="block w-full border-0 p-0 text-gray-900 placeholder-gray-500 focus:ring-0 sm:text-xl font-semibold"
              placeholder="Prompt Name"
            />
            <input
              type="text"
              value={promptDescription}
              onChange={(e) => setPromptDescription(e.target.value)}
              className="block w-full border-0 p-0 text-gray-500 placeholder-gray-400 focus:ring-0 sm:text-sm mt-1"
              placeholder="Add a description"
            />
          </div>
          <div className="mt-4 flex space-x-3 sm:mt-0">
            <button
              type="button"
              onClick={() => setShowSettings(!showSettings)}
              className="inline-flex items-center rounded-md bg-white px-3 py-2 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
            >
              <AdjustmentsHorizontalIcon className="-ml-0.5 mr-1.5 h-5 w-5 text-gray-400" aria-hidden="true" />
              Settings
            </button>
            <button
              type="button"
              onClick={handleSave}
              className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary-600"
            >
              <BookmarkIcon className="-ml-0.5 mr-1.5 h-5 w-5" aria-hidden="true" />
              Save
            </button>
          </div>
        </div>
      </div>

      {showSettings && (
        <div className="p-6 bg-gray-50 border-b border-gray-200">
          <h3 className="text-sm font-medium text-gray-900">Prompt Settings</h3>
          <div className="mt-4 grid grid-cols-1 gap-y-6 sm:grid-cols-2 sm:gap-x-4">
            <div>
              <label htmlFor="model" className="block text-sm font-medium text-gray-700">
                Model
              </label>
              <select
                id="model"
                name="model"
                value={selectedModel}
                onChange={(e) => setSelectedModel(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 py-2 pl-3 pr-10 text-base focus:border-primary-500 focus:outline-none focus:ring-primary-500 sm:text-sm"
              >
                {models.map((model) => (
                  <option key={model.id} value={model.id}>
                    {model.name}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label htmlFor="max-tokens" className="block text-sm font-medium text-gray-700">
                Max Tokens
              </label>
              <input
                type="number"
                name="max-tokens"
                id="max-tokens"
                value={maxTokens}
                onChange={(e) => setMaxTokens(Number(e.target.value))}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
              />
            </div>

            <div className="sm:col-span-2">
              <label htmlFor="temperature" className="block text-sm font-medium text-gray-700">
                Temperature: {temperature}
              </label>
              <input
                type="range"
                name="temperature"
                id="temperature"
                min="0"
                max="1"
                step="0.1"
                value={temperature}
                onChange={(e) => setTemperature(Number(e.target.value))}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
              />
              <div className="mt-1 flex justify-between text-xs text-gray-500">
                <span>Precise (0.0)</span>
                <span>Balanced (0.5)</span>
                <span>Creative (1.0)</span>
              </div>
            </div>

            <div className="sm:col-span-2">
              <div className="flex items-center justify-between">
                <h4 className="text-sm font-medium text-gray-900">Variables</h4>
                <button
                  type="button"
                  onClick={handleAddVariable}
                  className="inline-flex items-center rounded-md bg-white px-2.5 py-1.5 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
                >
                  Add Variable
                </button>
              </div>
              <div className="mt-2 space-y-3">
                {variables.map((variable, index) => (
                  <div key={index} className="grid grid-cols-12 gap-2 items-center">
                    <div className="col-span-3">
                      <input
                        type="text"
                        value={variable.name}
                        onChange={(e) => handleUpdateVariable(index, 'name', e.target.value)}
                        className="block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
                        placeholder="Name"
                      />
                    </div>
                    <div className="col-span-4">
                      <input
                        type="text"
                        value={variable.description}
                        onChange={(e) => handleUpdateVariable(index, 'description', e.target.value)}
                        className="block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
                        placeholder="Description"
                      />
                    </div>
                    <div className="col-span-4">
                      <input
                        type="text"
                        value={variable.defaultValue}
                        onChange={(e) => handleUpdateVariable(index, 'defaultValue', e.target.value)}
                        className="block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
                        placeholder="Default value"
                      />
                    </div>
                    <div className="col-span-1 flex justify-center">
                      <button
                        type="button"
                        onClick={() => handleRemoveVariable(index)}
                        className="text-gray-400 hover:text-gray-500"
                      >
                        <span className="sr-only">Remove</span>
                        <svg className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
                          <path d="M6.28 5.22a.75.75 0 00-1.06 1.06L8.94 10l-3.72 3.72a.75.75 0 101.06 1.06L10 11.06l3.72 3.72a.75.75 0 101.06-1.06L11.06 10l3.72-3.72a.75.75 0 00-1.06-1.06L10 8.94 6.28 5.22z" />
                        </svg>
                      </button>
                    </div>
                  </div>
                ))}
              </div>
              <div className="mt-2 flex items-center">
                <InformationCircleIcon className="h-5 w-5 text-gray-400 mr-2" aria-hidden="true" />
                <span className="text-xs text-gray-500">Use {{variable_name}} syntax in your prompt to insert variables</span>
              </div>
            </div>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 divide-y lg:divide-y-0 lg:divide-x divide-gray-200">
        <div className="p-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-sm font-medium text-gray-900">Prompt Template</h3>
            <div className="flex space-x-2">
              <button
                type="button"
                className="inline-flex items-center rounded-md bg-white px-2.5 py-1.5 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50"
              >
                <DocumentDuplicateIcon className="-ml-0.5 mr-1.5 h-4 w-4 text-gray-400" aria-hidden="true" />
                Copy
              </button>
            </div>
          </div>
          <div className="border border-gray-300 rounded-md overflow-hidden">
            <Editor
              height="400px"
              language="markdown"
              value={prompt}
              onChange={(value) => setPrompt(value || '')}
              options={{
                minimap: { enabled: false },
                scrollBeyondLastLine: false,
                wordWrap: 'on',
              }}
            />
          </div>
        </div>

        <div className="p-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-sm font-medium text-gray-900">Test Prompt</h3>
            <button
              type="button"
              onClick={handleTestPrompt}
              disabled={isGenerating}
              className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary-600 disabled:bg-gray-300 disabled:cursor-not-allowed"
            >
              {isGenerating ? (
                <>
                  <ArrowPathIcon className="-ml-0.5 mr-1.5 h-4 w-4 animate-spin" aria-hidden="true" />
                  Generating...
                </>
              ) : (
                <>
                  <PlayIcon className="-ml-0.5 mr-1.5 h-4 w-4" aria-hidden="true" />
                  Run
                </>
              )}
            </button>
          </div>

          <div className="space-y-4">
            <div>
              <label htmlFor="test-input" className="block text-sm font-medium text-gray-700 mb-1">
                Test Input
              </label>
              <textarea
                id="test-input"
                name="test-input"
                rows={3}
                value={testInput}
                onChange={(e) => setTestInput(e.target.value)}
                className="block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
                placeholder="Enter test input here..."
              />
            </div>

            <div>
              <label htmlFor="ai-response" className="block text-sm font-medium text-gray-700 mb-1">
                AI Response
              </label>
              <div className="bg-gray-50 rounded-md p-4 h-64 overflow-y-auto">
                {aiResponse ? (
                  <pre className="text-sm whitespace-pre-wrap">{aiResponse}</pre>
                ) : (
                  <div className="text-gray-400 text-sm italic">
                    {isGenerating ? 'Generating response...' : 'AI response will appear here'}
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}