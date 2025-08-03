import json
import logging
from typing import Dict, Any, List, Optional, Union

import openai
import requests
from fastapi import HTTPException

from app.core.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configure OpenAI API key
openai.api_key = settings.OPENAI_API_KEY


class AIService:
    """Service for interacting with AI models."""
    
    @staticmethod
    def execute_prompt(
        prompt_text: str,
        model: str = settings.DEFAULT_AI_MODEL,
        temperature: float = 0.7,
        max_tokens: int = 1000,
        variables: Dict[str, Any] = None,
        system_message: Optional[str] = None,
        history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """Execute a prompt with the specified AI model.
        
        Args:
            prompt_text: The prompt text to send to the AI model
            model: The AI model to use
            temperature: The temperature parameter for the AI model
            max_tokens: The maximum number of tokens to generate
            variables: Variables to substitute in the prompt
            system_message: Optional system message for chat models
            history: Optional conversation history for chat models
            
        Returns:
            Dict containing the AI response and metadata
        """
        # Apply variable substitution if variables are provided
        if variables:
            try:
                for key, value in variables.items():
                    placeholder = f"{{{key}}}"
                    prompt_text = prompt_text.replace(placeholder, str(value))
            except Exception as e:
                logger.error(f"Error substituting variables: {e}")
                raise HTTPException(
                    status_code=400,
                    detail=f"Error substituting variables: {str(e)}"
                )
        
        # Determine which AI provider to use based on the model name
        if model.startswith("gpt-") or model in ["text-davinci-003", "text-curie-001", "text-babbage-001", "text-ada-001"]:
            return AIService._execute_openai_prompt(
                prompt_text=prompt_text,
                model=model,
                temperature=temperature,
                max_tokens=max_tokens,
                system_message=system_message,
                history=history
            )
        elif model.startswith("hf-"):
            # Extract the actual model name from the prefix
            hf_model = model[3:]
            return AIService._execute_huggingface_prompt(
                prompt_text=prompt_text,
                model=hf_model,
                temperature=temperature,
                max_tokens=max_tokens
            )
        else:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported AI model: {model}"
            )
    
    @staticmethod
    def _execute_openai_prompt(
        prompt_text: str,
        model: str,
        temperature: float,
        max_tokens: int,
        system_message: Optional[str] = None,
        history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """Execute a prompt using OpenAI's API."""
        try:
            # Check if it's a chat model (GPT-3.5, GPT-4)
            is_chat_model = model.startswith("gpt-")
            
            if is_chat_model:
                # Prepare messages for chat models
                messages = []
                
                # Add system message if provided
                if system_message:
                    messages.append({"role": "system", "content": system_message})
                
                # Add conversation history if provided
                if history:
                    messages.extend(history)
                
                # Add the current prompt as a user message
                messages.append({"role": "user", "content": prompt_text})
                
                # Call the OpenAI Chat API
                response = openai.ChatCompletion.create(
                    model=model,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                
                # Extract the response text
                response_text = response.choices[0].message.content
                
                # Calculate token usage
                prompt_tokens = response.usage.prompt_tokens
                completion_tokens = response.usage.completion_tokens
                total_tokens = response.usage.total_tokens
            else:
                # Call the OpenAI Completion API for non-chat models
                response = openai.Completion.create(
                    model=model,
                    prompt=prompt_text,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                
                # Extract the response text
                response_text = response.choices[0].text
                
                # Calculate token usage
                prompt_tokens = response.usage.prompt_tokens
                completion_tokens = response.usage.completion_tokens
                total_tokens = response.usage.total_tokens
            
            # Return the response and metadata
            return {
                "text": response_text,
                "model": model,
                "provider": "openai",
                "usage": {
                    "prompt_tokens": prompt_tokens,
                    "completion_tokens": completion_tokens,
                    "total_tokens": total_tokens
                }
            }
        
        except openai.error.OpenAIError as e:
            logger.error(f"OpenAI API error: {e}")
            raise HTTPException(
                status_code=500,
                detail=f"OpenAI API error: {str(e)}"
            )
        except Exception as e:
            logger.error(f"Error executing OpenAI prompt: {e}")
            raise HTTPException(
                status_code=500,
                detail=f"Error executing prompt: {str(e)}"
            )
    
    @staticmethod
    def _execute_huggingface_prompt(
        prompt_text: str,
        model: str,
        temperature: float,
        max_tokens: int
    ) -> Dict[str, Any]:
        """Execute a prompt using Hugging Face's API."""
        try:
            # Prepare the API request
            api_url = f"https://api-inference.huggingface.co/models/{model}"
            headers = {"Authorization": f"Bearer {settings.HUGGINGFACE_API_KEY}"}
            payload = {
                "inputs": prompt_text,
                "parameters": {
                    "temperature": temperature,
                    "max_new_tokens": max_tokens,
                    "return_full_text": False
                }
            }
            
            # Call the Hugging Face API
            response = requests.post(api_url, headers=headers, json=payload)
            response.raise_for_status()
            
            # Parse the response
            result = response.json()
            
            # Extract the response text (format varies by model)
            if isinstance(result, list) and len(result) > 0:
                if isinstance(result[0], dict) and "generated_text" in result[0]:
                    response_text = result[0]["generated_text"]
                else:
                    response_text = str(result[0])
            else:
                response_text = str(result)
            
            # Return the response and metadata
            # Note: Hugging Face doesn't provide token usage information in the same way as OpenAI
            return {
                "text": response_text,
                "model": model,
                "provider": "huggingface",
                "usage": {
                    "prompt_tokens": None,  # Not available from Hugging Face
                    "completion_tokens": None,  # Not available from Hugging Face
                    "total_tokens": None  # Not available from Hugging Face
                }
            }
        
        except requests.exceptions.RequestException as e:
            logger.error(f"Hugging Face API request error: {e}")
            raise HTTPException(
                status_code=500,
                detail=f"Hugging Face API error: {str(e)}"
            )
        except Exception as e:
            logger.error(f"Error executing Hugging Face prompt: {e}")
            raise HTTPException(
                status_code=500,
                detail=f"Error executing prompt: {str(e)}"
            )
    
    @staticmethod
    def get_available_models() -> List[Dict[str, str]]:
        """Get a list of available AI models.
        
        Returns:
            List of dictionaries containing model information
        """
        models = [
            # OpenAI models
            {"id": "gpt-4", "name": "GPT-4", "provider": "openai", "description": "Most advanced OpenAI model"},
            {"id": "gpt-4-turbo", "name": "GPT-4 Turbo", "provider": "openai", "description": "Faster version of GPT-4"},
            {"id": "gpt-3.5-turbo", "name": "GPT-3.5 Turbo", "provider": "openai", "description": "Good balance of capability and cost"},
            {"id": "text-davinci-003", "name": "Davinci", "provider": "openai", "description": "Legacy completion model"},
            
            # Hugging Face models (examples)
            {"id": "hf-meta-llama/Llama-2-70b-chat-hf", "name": "Llama 2 (70B)", "provider": "huggingface", "description": "Meta's Llama 2 large language model"},
            {"id": "hf-mistralai/Mistral-7B-Instruct-v0.1", "name": "Mistral 7B", "provider": "huggingface", "description": "Mistral's 7B instruction-tuned model"},
            {"id": "hf-google/flan-t5-xxl", "name": "Flan-T5 XXL", "provider": "huggingface", "description": "Google's instruction-tuned T5 model"}
        ]
        
        return models


# Create a singleton instance
ai_service = AIService()