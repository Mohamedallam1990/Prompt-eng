import React, { useState, useCallback } from 'react';
import ReactFlow, {
  addEdge,
  Background,
  Controls,
  MiniMap,
  ReactFlowProvider,
  Node,
  Edge,
  Connection,
  useNodesState,
  useEdgesState,
  Panel,
} from 'react-flow-renderer';
import { 
  PlusIcon, 
  PlayIcon, 
  DocumentTextIcon,
  CogIcon,
  ArrowPathIcon,
  BookmarkIcon,
  InformationCircleIcon,
  DocumentDuplicateIcon,
  ArrowsPointingOutIcon,
  Cog6ToothIcon,
} from '@heroicons/react/24/outline';

interface WorkflowBuilderProps {
  initialNodes?: Node[];
  initialEdges?: Edge[];
  onSave?: (nodes: Node[], edges: Edge[], metadata: WorkflowMetadata) => void;
}

interface WorkflowMetadata {
  name: string;
  description: string;
  category: string;
  isActive: boolean;
}

// Node types for our workflow
const nodeTypes = {
  trigger: 'trigger',
  prompt: 'prompt',
  condition: 'condition',
  action: 'action',
  output: 'output',
};

// Sample node data for the sidebar
const nodeTemplates = [
  {
    type: nodeTypes.trigger,
    label: 'Email Received',
    category: 'Triggers',
    description: 'Start workflow when a new email is received',
    icon: DocumentTextIcon,
  },
  {
    type: nodeTypes.trigger,
    label: 'Form Submission',
    category: 'Triggers',
    description: 'Start workflow when a form is submitted',
    icon: DocumentTextIcon,
  },
  {
    type: nodeTypes.prompt,
    label: 'Classify Text',
    category: 'AI Prompts',
    description: 'Use AI to classify text content',
    icon: DocumentTextIcon,
  },
  {
    type: nodeTypes.prompt,
    label: 'Generate Response',
    category: 'AI Prompts',
    description: 'Generate a response based on input',
    icon: DocumentTextIcon,
  },
  {
    type: nodeTypes.condition,
    label: 'Branch Condition',
    category: 'Logic',
    description: 'Create a conditional branch in your workflow',
    icon: CogIcon,
  },
  {
    type: nodeTypes.action,
    label: 'Send Email',
    category: 'Actions',
    description: 'Send an email with dynamic content',
    icon: DocumentTextIcon,
  },
  {
    type: nodeTypes.action,
    label: 'Create Ticket',
    category: 'Actions',
    description: 'Create a ticket in your support system',
    icon: DocumentTextIcon,
  },
  {
    type: nodeTypes.output,
    label: 'Save to Database',
    category: 'Outputs',
    description: 'Save workflow results to a database',
    icon: DocumentTextIcon,
  },
];

// Group node templates by category
const groupedNodeTemplates = nodeTemplates.reduce<Record<string, typeof nodeTemplates>>((acc, node) => {
  if (!acc[node.category]) {
    acc[node.category] = [];
  }
  acc[node.category].push(node);
  return acc;
}, {});

// Custom node styles based on type
const getNodeStyle = (type: string) => {
  switch (type) {
    case nodeTypes.trigger:
      return { backgroundColor: '#e0f2fe', borderColor: '#0ea5e9' };
    case nodeTypes.prompt:
      return { backgroundColor: '#ede9fe', borderColor: '#8b5cf6' };
    case nodeTypes.condition:
      return { backgroundColor: '#fef3c7', borderColor: '#f59e0b' };
    case nodeTypes.action:
      return { backgroundColor: '#d1fae5', borderColor: '#10b981' };
    case nodeTypes.output:
      return { backgroundColor: '#fee2e2', borderColor: '#ef4444' };
    default:
      return { backgroundColor: '#f3f4f6', borderColor: '#9ca3af' };
  }
};

export default function WorkflowBuilder({ initialNodes = [], initialEdges = [], onSave }: WorkflowBuilderProps) {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);
  const [workflowName, setWorkflowName] = useState('New Workflow');
  const [workflowDescription, setWorkflowDescription] = useState('Description of what this workflow does');
  const [workflowCategory, setWorkflowCategory] = useState('Customer Support');
  const [isActive, setIsActive] = useState(false);
  const [selectedNode, setSelectedNode] = useState<Node | null>(null);
  const [showSettings, setShowSettings] = useState(false);
  const [isRunning, setIsRunning] = useState(false);
  
  // Handle connections between nodes
  const onConnect = useCallback((params: Connection) => {
    setEdges((eds) => addEdge({ ...params, animated: true }, eds));
  }, [setEdges]);

  // Handle drag and drop from sidebar
  const onDragStart = (event: React.DragEvent, nodeTemplate: any) => {
    event.dataTransfer.setData('application/reactflow', JSON.stringify(nodeTemplate));
    event.dataTransfer.effectAllowed = 'move';
  };

  const onDragOver = useCallback((event: React.DragEvent) => {
    event.preventDefault();
    event.dataTransfer.dropEffect = 'move';
  }, []);

  const onDrop = useCallback(
    (event: React.DragEvent) => {
      event.preventDefault();

      const reactFlowBounds = event.currentTarget.getBoundingClientRect();
      const data = event.dataTransfer.getData('application/reactflow');
      
      if (!data) return;
      
      const nodeTemplate = JSON.parse(data);
      const position = {
        x: event.clientX - reactFlowBounds.left,
        y: event.clientY - reactFlowBounds.top,
      };

      const newNode = {
        id: `${nodeTemplate.type}-${Date.now()}`,
        type: 'default',
        position,
        data: { 
          label: nodeTemplate.label,
          type: nodeTemplate.type,
          description: nodeTemplate.description,
          icon: nodeTemplate.icon,
        },
        style: getNodeStyle(nodeTemplate.type),
      };

      setNodes((nds) => nds.concat(newNode));
    },
    [setNodes]
  );

  const onNodeClick = useCallback((event: React.MouseEvent, node: Node) => {
    setSelectedNode(node);
  }, []);

  const handleSave = () => {
    if (onSave) {
      onSave(nodes, edges, {
        name: workflowName,
        description: workflowDescription,
        category: workflowCategory,
        isActive,
      });
    }
  };

  const handleRunWorkflow = () => {
    setIsRunning(true);
    
    // Simulate workflow execution
    setTimeout(() => {
      setIsRunning(false);
      // In a real app, this would show execution results
      alert('Workflow executed successfully!');
    }, 2000);
  };

  return (
    <div className="bg-white shadow rounded-lg overflow-hidden">
      <div className="p-6 border-b border-gray-200">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between">
          <div className="flex-1">
            <input
              type="text"
              value={workflowName}
              onChange={(e) => setWorkflowName(e.target.value)}
              className="block w-full border-0 p-0 text-gray-900 placeholder-gray-500 focus:ring-0 sm:text-xl font-semibold"
              placeholder="Workflow Name"
            />
            <input
              type="text"
              value={workflowDescription}
              onChange={(e) => setWorkflowDescription(e.target.value)}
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
              <Cog6ToothIcon className="-ml-0.5 mr-1.5 h-5 w-5 text-gray-400" aria-hidden="true" />
              Settings
            </button>
            <button
              type="button"
              onClick={handleRunWorkflow}
              disabled={isRunning || nodes.length === 0}
              className="inline-flex items-center rounded-md bg-green-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-green-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-green-600 disabled:bg-gray-300 disabled:cursor-not-allowed"
            >
              {isRunning ? (
                <>
                  <ArrowPathIcon className="-ml-0.5 mr-1.5 h-5 w-5 animate-spin" aria-hidden="true" />
                  Running...
                </>
              ) : (
                <>
                  <PlayIcon className="-ml-0.5 mr-1.5 h-5 w-5" aria-hidden="true" />
                  Run
                </>
              )}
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
          <h3 className="text-sm font-medium text-gray-900">Workflow Settings</h3>
          <div className="mt-4 grid grid-cols-1 gap-y-6 sm:grid-cols-2 sm:gap-x-4">
            <div>
              <label htmlFor="category" className="block text-sm font-medium text-gray-700">
                Category
              </label>
              <select
                id="category"
                name="category"
                value={workflowCategory}
                onChange={(e) => setWorkflowCategory(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 py-2 pl-3 pr-10 text-base focus:border-primary-500 focus:outline-none focus:ring-primary-500 sm:text-sm"
              >
                <option>Customer Support</option>
                <option>Content Generation</option>
                <option>Data Processing</option>
                <option>Sales & Marketing</option>
              </select>
            </div>

            <div className="flex items-center">
              <label htmlFor="active-status" className="block text-sm font-medium text-gray-700 mr-4">
                Workflow Status
              </label>
              <button
                type="button"
                onClick={() => setIsActive(!isActive)}
                className={`
                  relative inline-flex h-6 w-11 flex-shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors duration-200 ease-in-out focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2
                  ${isActive ? 'bg-primary-600' : 'bg-gray-200'}
                `}
              >
                <span className="sr-only">Use setting</span>
                <span
                  aria-hidden="true"
                  className={`
                    pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow ring-0 transition duration-200 ease-in-out
                    ${isActive ? 'translate-x-5' : 'translate-x-0'}
                  `}
                />
              </button>
              <span className="ml-2 text-sm text-gray-500">
                {isActive ? 'Active' : 'Inactive'}
              </span>
            </div>
          </div>
        </div>
      )}

      <div className="grid grid-cols-12 h-[600px]">
        {/* Sidebar with node templates */}
        <div className="col-span-3 border-r border-gray-200 overflow-y-auto p-4">
          <h3 className="text-sm font-medium text-gray-900 mb-4">Workflow Components</h3>
          
          {Object.entries(groupedNodeTemplates).map(([category, templates]) => (
            <div key={category} className="mb-6">
              <h4 className="text-xs font-medium text-gray-500 uppercase tracking-wider mb-2">{category}</h4>
              <div className="space-y-2">
                {templates.map((template, index) => (
                  <div
                    key={`${template.type}-${index}`}
                    className="flex items-center p-2 border border-gray-200 rounded-md cursor-move hover:bg-gray-50"
                    draggable
                    onDragStart={(event) => onDragStart(event, template)}
                  >
                    <div className="flex-shrink-0 h-8 w-8 rounded-md flex items-center justify-center" style={getNodeStyle(template.type)}>
                      <template.icon className="h-5 w-5" aria-hidden="true" />
                    </div>
                    <div className="ml-3">
                      <p className="text-sm font-medium text-gray-900">{template.label}</p>
                      <p className="text-xs text-gray-500 truncate">{template.description}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>

        {/* Flow canvas */}
        <div className="col-span-9 relative">
          <ReactFlowProvider>
            <div className="h-full" onDragOver={onDragOver} onDrop={onDrop}>
              <ReactFlow
                nodes={nodes}
                edges={edges}
                onNodesChange={onNodesChange}
                onEdgesChange={onEdgesChange}
                onConnect={onConnect}
                onNodeClick={onNodeClick}
                fitView
              >
                <Controls />
                <MiniMap />
                <Background color="#f8fafc" gap={16} />
                <Panel position="top-right">
                  <div className="bg-white p-2 rounded-md shadow-sm flex space-x-2">
                    <button
                      type="button"
                      className="p-1 text-gray-400 hover:text-gray-500"
                      title="Zoom to fit"
                    >
                      <ArrowsPointingOutIcon className="h-5 w-5" aria-hidden="true" />
                    </button>
                    <button
                      type="button"
                      className="p-1 text-gray-400 hover:text-gray-500"
                      title="Copy workflow"
                    >
                      <DocumentDuplicateIcon className="h-5 w-5" aria-hidden="true" />
                    </button>
                  </div>
                </Panel>
              </ReactFlow>
            </div>
          </ReactFlowProvider>

          {/* Empty state */}
          {nodes.length === 0 && (
            <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
              <div className="text-center p-6 max-w-sm">
                <div className="mx-auto h-12 w-12 rounded-full bg-gray-100 flex items-center justify-center">
                  <PlusIcon className="h-6 w-6 text-gray-400" aria-hidden="true" />
                </div>
                <h3 className="mt-2 text-sm font-medium text-gray-900">No components</h3>
                <p className="mt-1 text-sm text-gray-500">
                  Drag components from the sidebar to start building your workflow.
                </p>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Node properties panel */}
      {selectedNode && (
        <div className="border-t border-gray-200 p-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-sm font-medium text-gray-900">Component Properties</h3>
            <button
              type="button"
              onClick={() => setSelectedNode(null)}
              className="text-gray-400 hover:text-gray-500"
            >
              <span className="sr-only">Close panel</span>
              <svg className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
                <path d="M6.28 5.22a.75.75 0 00-1.06 1.06L8.94 10l-3.72 3.72a.75.75 0 101.06 1.06L10 11.06l3.72 3.72a.75.75 0 101.06-1.06L11.06 10l3.72-3.72a.75.75 0 00-1.06-1.06L10 8.94 6.28 5.22z" />
              </svg>
            </button>
          </div>

          <div className="space-y-4">
            <div>
              <label htmlFor="node-name" className="block text-sm font-medium text-gray-700">
                Name
              </label>
              <input
                type="text"
                id="node-name"
                value={selectedNode.data.label}
                onChange={(e) => {
                  const updatedNodes = nodes.map(node => {
                    if (node.id === selectedNode.id) {
                      return {
                        ...node,
                        data: {
                          ...node.data,
                          label: e.target.value
                        }
                      };
                    }
                    return node;
                  });
                  setNodes(updatedNodes);
                  setSelectedNode({
                    ...selectedNode,
                    data: {
                      ...selectedNode.data,
                      label: e.target.value
                    }
                  });
                }}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700">
                Type
              </label>
              <div className="mt-1 flex items-center">
                <div className="h-8 w-8 rounded-md flex items-center justify-center" style={getNodeStyle(selectedNode.data.type)}>
                  <DocumentTextIcon className="h-5 w-5" aria-hidden="true" />
                </div>
                <span className="ml-3 text-sm text-gray-500">{selectedNode.data.type}</span>
              </div>
            </div>

            <div>
              <label htmlFor="node-description" className="block text-sm font-medium text-gray-700">
                Description
              </label>
              <textarea
                id="node-description"
                rows={3}
                value={selectedNode.data.description}
                onChange={(e) => {
                  const updatedNodes = nodes.map(node => {
                    if (node.id === selectedNode.id) {
                      return {
                        ...node,
                        data: {
                          ...node.data,
                          description: e.target.value
                        }
                      };
                    }
                    return node;
                  });
                  setNodes(updatedNodes);
                  setSelectedNode({
                    ...selectedNode,
                    data: {
                      ...selectedNode.data,
                      description: e.target.value
                    }
                  });
                }}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
              />
            </div>

            {/* Additional properties based on node type would go here */}
            <div className="pt-2">
              <div className="flex items-center">
                <InformationCircleIcon className="h-5 w-5 text-gray-400 mr-2" aria-hidden="true" />
                <span className="text-xs text-gray-500">Additional configuration options will appear based on the component type.</span>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}