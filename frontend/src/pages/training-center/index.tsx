import React, { useState } from 'react';
import MainLayout from '../../components/layouts/MainLayout';
import { 
  AcademicCapIcon, 
  BookOpenIcon, 
  PlayIcon, 
  UserGroupIcon,
  ClockIcon,
  StarIcon,
  CheckCircleIcon,
  ArrowRightIcon,
  DocumentTextIcon,
  VideoCameraIcon,
  ChatBubbleLeftRightIcon,
  BeakerIcon,
} from '@heroicons/react/24/outline';
import { StarIcon as StarIconSolid } from '@heroicons/react/24/solid';
import Link from 'next/link';

interface Course {
  id: string;
  title: string;
  description: string;
  level: 'Beginner' | 'Intermediate' | 'Advanced';
  duration: string;
  modules: number;
  rating: number;
  enrolled: number;
  completed: boolean;
  progress: number;
  image: string;
  instructor: string;
}

interface Resource {
  id: string;
  title: string;
  description: string;
  type: 'Article' | 'Video' | 'Template' | 'Case Study';
  isFavorite: boolean;
  date: string;
  readTime?: string;
  watchTime?: string;
}

const courses: Course[] = [
  {
    id: '1',
    title: 'Prompt Engineering Fundamentals',
    description: 'Learn the basics of crafting effective prompts for AI models like GPT-4 and Claude.',
    level: 'Beginner',
    duration: '2 hours',
    modules: 5,
    rating: 4.8,
    enrolled: 1245,
    completed: false,
    progress: 0,
    image: '/images/course-prompt-basics.jpg',
    instructor: 'Dr. Sarah Chen',
  },
  {
    id: '2',
    title: 'Advanced Workflow Automation',
    description: 'Master the art of connecting AI services into powerful automated workflows.',
    level: 'Intermediate',
    duration: '3.5 hours',
    modules: 8,
    rating: 4.6,
    enrolled: 876,
    completed: false,
    progress: 35,
    image: '/images/course-workflow.jpg',
    instructor: 'Michael Rodriguez',
  },
  {
    id: '3',
    title: 'AI-Powered Customer Support',
    description: 'Build intelligent support systems that leverage AI to improve customer satisfaction.',
    level: 'Intermediate',
    duration: '4 hours',
    modules: 6,
    rating: 4.7,
    enrolled: 932,
    completed: true,
    progress: 100,
    image: '/images/course-customer-support.jpg',
    instructor: 'Emily Watson',
  },
  {
    id: '4',
    title: 'Optimizing AI Performance',
    description: 'Advanced techniques for fine-tuning and optimizing AI models for specific use cases.',
    level: 'Advanced',
    duration: '5 hours',
    modules: 10,
    rating: 4.9,
    enrolled: 543,
    completed: false,
    progress: 15,
    image: '/images/course-optimization.jpg',
    instructor: 'Dr. James Liu',
  },
];

const resources: Resource[] = [
  {
    id: '1',
    title: 'The Art of Prompt Design',
    description: 'Learn how to craft prompts that generate exactly the output you need from AI models.',
    type: 'Article',
    isFavorite: true,
    date: '2023-09-15',
    readTime: '8 min read',
  },
  {
    id: '2',
    title: 'Building Multi-Step AI Workflows',
    description: 'A comprehensive video tutorial on creating complex AI workflows with multiple steps.',
    type: 'Video',
    isFavorite: false,
    date: '2023-10-02',
    watchTime: '22 min',
  },
  {
    id: '3',
    title: 'Content Generation Template Pack',
    description: 'Ready-to-use templates for blog posts, social media, and marketing copy generation.',
    type: 'Template',
    isFavorite: true,
    date: '2023-08-28',
  },
  {
    id: '4',
    title: 'How Company X Reduced Support Costs by 45%',
    description: 'A detailed case study on implementing AI-powered customer support workflows.',
    type: 'Case Study',
    isFavorite: false,
    date: '2023-09-20',
    readTime: '15 min read',
  },
];

export default function TrainingCenter() {
  const [activeTab, setActiveTab] = useState('courses');
  const [searchQuery, setSearchQuery] = useState('');
  const [favoriteResources, setFavoriteResources] = useState<string[]>(
    resources.filter(r => r.isFavorite).map(r => r.id)
  );

  const toggleFavorite = (id: string) => {
    if (favoriteResources.includes(id)) {
      setFavoriteResources(favoriteResources.filter(resourceId => resourceId !== id));
    } else {
      setFavoriteResources([...favoriteResources, id]);
    }
  };

  const getLevelColor = (level: string) => {
    switch (level) {
      case 'Beginner':
        return 'bg-green-100 text-green-800';
      case 'Intermediate':
        return 'bg-blue-100 text-blue-800';
      case 'Advanced':
        return 'bg-purple-100 text-purple-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  const getResourceTypeIcon = (type: string) => {
    switch (type) {
      case 'Article':
        return <DocumentTextIcon className="h-5 w-5" aria-hidden="true" />;
      case 'Video':
        return <VideoCameraIcon className="h-5 w-5" aria-hidden="true" />;
      case 'Template':
        return <DocumentTextIcon className="h-5 w-5" aria-hidden="true" />;
      case 'Case Study':
        return <ChatBubbleLeftRightIcon className="h-5 w-5" aria-hidden="true" />;
      default:
        return <DocumentTextIcon className="h-5 w-5" aria-hidden="true" />;
    }
  };

  const getResourceTypeColor = (type: string) => {
    switch (type) {
      case 'Article':
        return 'bg-blue-100 text-blue-800';
      case 'Video':
        return 'bg-red-100 text-red-800';
      case 'Template':
        return 'bg-green-100 text-green-800';
      case 'Case Study':
        return 'bg-purple-100 text-purple-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <MainLayout>
      <div className="px-4 py-5 sm:px-6">
        <div className="md:flex md:items-center md:justify-between">
          <div className="min-w-0 flex-1">
            <h2 className="text-2xl font-bold leading-7 text-gray-900 sm:truncate sm:text-3xl sm:tracking-tight">
              Training Center
            </h2>
            <p className="mt-1 text-sm text-gray-500">
              Learn how to master AI prompts and workflows with our comprehensive training resources.
            </p>
          </div>
        </div>
      </div>

      <div className="mx-auto px-4 sm:px-6 lg:px-8">
        {/* Tabs */}
        <div className="border-b border-gray-200">
          <nav className="-mb-px flex space-x-8" aria-label="Tabs">
            <button
              onClick={() => setActiveTab('courses')}
              className={`${activeTab === 'courses'
                ? 'border-primary-500 text-primary-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                } whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm`}
            >
              <AcademicCapIcon
                className={`-ml-0.5 mr-2 h-5 w-5 inline-block ${activeTab === 'courses' ? 'text-primary-500' : 'text-gray-400'}`}
                aria-hidden="true"
              />
              Courses
            </button>
            <button
              onClick={() => setActiveTab('resources')}
              className={`${activeTab === 'resources'
                ? 'border-primary-500 text-primary-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                } whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm`}
            >
              <BookOpenIcon
                className={`-ml-0.5 mr-2 h-5 w-5 inline-block ${activeTab === 'resources' ? 'text-primary-500' : 'text-gray-400'}`}
                aria-hidden="true"
              />
              Resources
            </button>
            <button
              onClick={() => setActiveTab('playground')}
              className={`${activeTab === 'playground'
                ? 'border-primary-500 text-primary-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                } whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm`}
            >
              <BeakerIcon
                className={`-ml-0.5 mr-2 h-5 w-5 inline-block ${activeTab === 'playground' ? 'text-primary-500' : 'text-gray-400'}`}
                aria-hidden="true"
              />
              AI Playground
            </button>
          </nav>
        </div>

        {/* Search */}
        <div className="mt-6 mb-6">
          <div className="relative flex items-center">
            <input
              type="text"
              name="search"
              id="search"
              placeholder={`Search ${activeTab === 'courses' ? 'courses' : 'resources'}...`}
              className="shadow-sm focus:ring-primary-500 focus:border-primary-500 block w-full sm:text-sm border-gray-300 rounded-md"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
            <div className="absolute inset-y-0 right-0 flex py-1.5 pr-1.5">
              <kbd className="inline-flex items-center border border-gray-200 rounded px-2 text-sm font-sans font-medium text-gray-400">
                ⌘K
              </kbd>
            </div>
          </div>
        </div>

        {/* Courses Tab */}
        {activeTab === 'courses' && (
          <div className="mt-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">My Learning Path</h3>
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
              {courses.map((course) => (
                <div key={course.id} className="bg-white overflow-hidden shadow rounded-lg hover:shadow-md transition-shadow duration-300">
                  <div className="h-48 bg-gray-200 relative">
                    {/* This would be an actual image in a real app */}
                    <div className="absolute inset-0 flex items-center justify-center bg-gray-100">
                      <AcademicCapIcon className="h-20 w-20 text-gray-400" aria-hidden="true" />
                    </div>
                    <div className="absolute top-2 right-2">
                      <span
                        className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getLevelColor(
                          course.level
                        )}`}
                      >
                        {course.level}
                      </span>
                    </div>
                    {course.completed && (
                      <div className="absolute top-2 left-2">
                        <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                          <CheckCircleIcon className="-ml-0.5 mr-1.5 h-4 w-4" aria-hidden="true" />
                          Completed
                        </span>
                      </div>
                    )}
                  </div>
                  <div className="px-4 py-4">
                    <h4 className="text-lg font-medium text-gray-900 truncate">
                      <Link href={`/training-center/courses/${course.id}`} className="hover:text-primary-600 focus:outline-none">
                        {course.title}
                      </Link>
                    </h4>
                    <p className="mt-1 text-sm text-gray-500 line-clamp-2">{course.description}</p>
                    <div className="mt-4 flex items-center justify-between">
                      <div className="flex items-center">
                        <UserGroupIcon className="flex-shrink-0 mr-1.5 h-4 w-4 text-gray-400" aria-hidden="true" />
                        <span className="text-sm text-gray-500">{course.enrolled.toLocaleString()} enrolled</span>
                      </div>
                      <div className="flex items-center">
                        <ClockIcon className="flex-shrink-0 mr-1.5 h-4 w-4 text-gray-400" aria-hidden="true" />
                        <span className="text-sm text-gray-500">{course.duration}</span>
                      </div>
                    </div>
                    <div className="mt-2 flex items-center">
                      <div className="flex items-center">
                        {[0, 1, 2, 3, 4].map((rating) => (
                          <StarIconSolid
                            key={rating}
                            className={`${rating < Math.floor(course.rating) ? 'text-yellow-400' : 'text-gray-200'} h-4 w-4 flex-shrink-0`}
                            aria-hidden="true"
                          />
                        ))}
                      </div>
                      <p className="ml-2 text-sm text-gray-500">{course.rating} ({Math.floor(Math.random() * 100) + 50} reviews)</p>
                    </div>
                    {course.progress > 0 && !course.completed && (
                      <div className="mt-4">
                        <div className="flex items-center justify-between text-sm">
                          <div>Progress</div>
                          <div>{course.progress}%</div>
                        </div>
                        <div className="mt-1 w-full bg-gray-200 rounded-full h-2.5">
                          <div
                            className="bg-primary-600 h-2.5 rounded-full"
                            style={{ width: `${course.progress}%` }}
                          ></div>
                        </div>
                      </div>
                    )}
                  </div>
                  <div className="bg-gray-50 px-4 py-3 border-t border-gray-200">
                    <Link
                      href={`/training-center/courses/${course.id}`}
                      className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded-md shadow-sm text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                    >
                      {course.progress > 0 && !course.completed ? (
                        <>Continue<ArrowRightIcon className="ml-1.5 h-4 w-4" aria-hidden="true" /></>
                      ) : course.completed ? (
                        <>Review Course<ArrowRightIcon className="ml-1.5 h-4 w-4" aria-hidden="true" /></>
                      ) : (
                        <>Start Course<PlayIcon className="ml-1.5 h-4 w-4" aria-hidden="true" /></>
                      )}
                    </Link>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Resources Tab */}
        {activeTab === 'resources' && (
          <div className="mt-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Learning Resources</h3>
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {resources.map((resource) => (
                <div key={resource.id} className="bg-white overflow-hidden shadow rounded-lg hover:shadow-md transition-shadow duration-300">
                  <div className="px-4 py-5 sm:p-6">
                    <div className="flex items-start justify-between">
                      <div className="flex-1 min-w-0">
                        <div className="flex items-center">
                          <h4 className="text-lg font-medium text-gray-900 truncate">
                            <Link href={`/training-center/resources/${resource.id}`} className="hover:text-primary-600 focus:outline-none">
                              {resource.title}
                            </Link>
                          </h4>
                          <button
                            type="button"
                            onClick={() => toggleFavorite(resource.id)}
                            className="ml-2 text-gray-400 hover:text-yellow-400 focus:outline-none"
                          >
                            {favoriteResources.includes(resource.id) ? (
                              <StarIconSolid className="h-5 w-5 text-yellow-400" aria-hidden="true" />
                            ) : (
                              <StarIcon className="h-5 w-5" aria-hidden="true" />
                            )}
                            <span className="sr-only">Toggle favorite</span>
                          </button>
                        </div>
                        <p className="mt-1 text-sm text-gray-500 line-clamp-3">{resource.description}</p>
                      </div>
                      <div className="ml-4 flex-shrink-0">
                        <span
                          className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getResourceTypeColor(
                            resource.type
                          )}`}
                        >
                          <span className="flex-shrink-0 mr-1.5">{getResourceTypeIcon(resource.type)}</span>
                          {resource.type}
                        </span>
                      </div>
                    </div>

                    <div className="mt-4 flex items-center justify-between text-sm">
                      <div className="flex items-center text-gray-500">
                        <ClockIcon className="flex-shrink-0 mr-1.5 h-4 w-4" aria-hidden="true" />
                        <span>{resource.readTime || resource.watchTime || 'Quick read'}</span>
                      </div>
                      <div className="text-gray-500">
                        Added {resource.date}
                      </div>
                    </div>
                  </div>

                  <div className="bg-gray-50 px-4 py-4 sm:px-6 border-t border-gray-200">
                    <Link
                      href={`/training-center/resources/${resource.id}`}
                      className="inline-flex items-center px-3 py-1.5 border border-transparent text-xs font-medium rounded-md shadow-sm text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                    >
                      {resource.type === 'Video' ? (
                        <>Watch Now<PlayIcon className="ml-1.5 h-4 w-4" aria-hidden="true" /></>
                      ) : (
                        <>View Resource<ArrowRightIcon className="ml-1.5 h-4 w-4" aria-hidden="true" /></>
                      )}
                    </Link>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* AI Playground Tab */}
        {activeTab === 'playground' && (
          <div className="mt-6">
            <div className="bg-white shadow rounded-lg overflow-hidden">
              <div className="px-4 py-5 sm:p-6">
                <h3 className="text-lg font-medium text-gray-900 mb-2">AI Prompt Playground</h3>
                <p className="text-sm text-gray-500 mb-6">
                  Practice your prompt engineering skills in a safe environment. Test different prompts and see how the AI responds.
                </p>

                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  <div>
                    <label htmlFor="model" className="block text-sm font-medium text-gray-700 mb-1">
                      AI Model
                    </label>
                    <select
                      id="model"
                      name="model"
                      className="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-primary-500 focus:border-primary-500 sm:text-sm rounded-md"
                    >
                      <option>GPT-4</option>
                      <option>GPT-3.5 Turbo</option>
                      <option>Claude 2</option>
                      <option>Llama 3</option>
                    </select>

                    <div className="mt-4">
                      <label htmlFor="prompt" className="block text-sm font-medium text-gray-700 mb-1">
                        Your Prompt
                      </label>
                      <textarea
                        id="prompt"
                        name="prompt"
                        rows={8}
                        className="shadow-sm focus:ring-primary-500 focus:border-primary-500 block w-full sm:text-sm border-gray-300 rounded-md"
                        placeholder="Enter your prompt here..."
                        defaultValue="Write a concise summary of the key points in the latest quarterly earnings report."
                      />
                    </div>

                    <div className="mt-4 flex items-center justify-between">
                      <div>
                        <label htmlFor="temperature" className="block text-sm font-medium text-gray-700 mb-1">
                          Temperature: 0.7
                        </label>
                        <input
                          type="range"
                          id="temperature"
                          name="temperature"
                          min="0"
                          max="1"
                          step="0.1"
                          defaultValue="0.7"
                          className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer"
                        />
                      </div>
                    </div>

                    <div className="mt-6">
                      <button
                        type="button"
                        className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                      >
                        <PlayIcon className="-ml-1 mr-2 h-5 w-5" aria-hidden="true" />
                        Run Prompt
                      </button>
                    </div>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      AI Response
                    </label>
                    <div className="bg-gray-50 rounded-md p-4 h-[350px] overflow-y-auto border border-gray-200">
                      <p className="text-sm text-gray-700">
                        <strong>Key Points from Q3 2023 Earnings Report:</strong>
                      </p>
                      <ul className="mt-2 text-sm text-gray-700 space-y-1 list-disc pl-5">
                        <li>Revenue increased 15% year-over-year to $12.8 billion, exceeding analyst expectations of $12.2 billion</li>
                        <li>Operating margin improved to 28%, up from 24% in the same quarter last year</li>
                        <li>Cloud services division grew 32%, becoming the largest revenue segment for the first time</li>
                        <li>International markets now represent 45% of total revenue, up from 38% last year</li>
                        <li>Company announced a $5 billion stock buyback program</li>
                        <li>Raised full-year guidance: now expects 18-20% revenue growth vs. previous 15-17% estimate</li>
                      </ul>
                      <p className="mt-2 text-sm text-gray-700">
                        The report indicates strong momentum in cloud services and international expansion, with improved profitability metrics across all business segments.
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <div className="mt-6 bg-white shadow rounded-lg overflow-hidden">
              <div className="px-4 py-5 sm:p-6">
                <h3 className="text-lg font-medium text-gray-900 mb-2">Prompt Templates</h3>
                <p className="text-sm text-gray-500 mb-6">
                  Try these templates to see different types of prompts in action.
                </p>

                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                  {[
                    {
                      title: 'Content Summarization',
                      description: 'Extract key points from long-form content',
                      prompt: 'Summarize the following text in 3-5 bullet points: [TEXT]',
                    },
                    {
                      title: 'Creative Writing',
                      description: 'Generate creative content based on parameters',
                      prompt: 'Write a short story about [TOPIC] in the style of [AUTHOR]',
                    },
                    {
                      title: 'Data Analysis',
                      description: 'Extract insights from structured data',
                      prompt: 'Analyze the following data and identify trends: [DATA]',
                    },
                    {
                      title: 'Customer Support',
                      description: 'Generate helpful responses to customer inquiries',
                      prompt: 'Write a helpful response to this customer question: [QUESTION]',
                    },
                    {
                      title: 'Code Generation',
                      description: 'Generate code snippets based on requirements',
                      prompt: 'Write a [LANGUAGE] function that [REQUIREMENT]',
                    },
                    {
                      title: 'Persona-Based',
                      description: 'Generate content from a specific perspective',
                      prompt: 'As a [PERSONA], provide advice on [TOPIC]',
                    },
                  ].map((template, index) => (
                    <div key={index} className="border border-gray-200 rounded-md p-4 hover:border-primary-500 hover:shadow-sm transition-all duration-200">
                      <h4 className="font-medium text-gray-900">{template.title}</h4>
                      <p className="mt-1 text-sm text-gray-500">{template.description}</p>
                      <div className="mt-2 text-xs bg-gray-50 p-2 rounded border border-gray-200">
                        <code className="text-gray-800">{template.prompt}</code>
                      </div>
                      <button
                        type="button"
                        className="mt-3 inline-flex items-center px-2.5 py-1.5 border border-gray-300 shadow-sm text-xs font-medium rounded text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                      >
                        Use Template
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </MainLayout>
  );
}