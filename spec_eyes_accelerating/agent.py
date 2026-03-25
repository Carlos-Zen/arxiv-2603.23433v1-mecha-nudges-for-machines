"""
Main Agent Implementation
Based on: SpecEyes: Accelerating Agentic Multimodal LLMs via Speculative Perception and Planning
"""

import asyncio
from typing import Any, Dict, List, Optional, Callable
from dataclasses import dataclass, field
import json
import logging

from .utils import setup_logging, validate_input

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


@dataclass
class AgentState:
    """Agent state container"""
    memory: Dict[str, Any] = field(default_factory=dict)
    context: Dict[str, Any] = field(default_factory=dict)
    history: List[Dict] = field(default_factory=list)


class Agent:
    """
    Main Agent class implementing the paper's approach.
    
    Paper: SpecEyes: Accelerating Agentic Multimodal LLMs via Speculative Perception and Planning
    arXiv ID: 2603.23483v1
    """
    
    def __init__(
        self,
        config: Optional[Dict] = None,
        tools: Optional[List[Callable]] = None,
        memory_backend: Optional[Any] = None
    ):
        """
        Initialize the agent.
        
        Args:
            config: Configuration dictionary
            tools: List of available tools/functions
            memory_backend: Optional memory storage backend
        """
        self.config = config or {}
        self.tools = tools or []
        self.memory_backend = memory_backend
        self.state = AgentState()
        
        # Initialize components
        self._setup_components()
        
        logger.info(f"Agent initialized: {self.__class__.__name__}")
    
    def _setup_components(self):
        """Setup agent components"""
        # Override in subclasses
        pass
    
    async def run(
        self,
        task: str,
        context: Optional[Dict] = None,
        max_iterations: int = 10
    ) -> Dict[str, Any]:
        """
        Run the agent on a task.
        
        Args:
            task: The task description
            context: Additional context
            max_iterations: Maximum number of iterations
            
        Returns:
            Result dictionary with output and metadata
        """
        logger.info(f"Starting task: {task[:50]}...")
        
        # Update context
        if context:
            self.state.context.update(context)
        
        # Main execution loop
        for iteration in range(max_iterations):
            logger.debug(f"Iteration {iteration + 1}/{max_iterations}")
            
            # Perceive
            observation = self._perceive(task)
            
            # Think
            reasoning = self._think(observation, task)
            
            # Act
            action = self._act(reasoning)
            
            # Update state
            self._update_state(observation, action)
            
            # Check if done
            if self._is_complete(task, action):
                break
        
        result = {
            "output": action,
            "iterations": iteration + 1,
            "state": self._serialize_state()
        }
        
        logger.info(f"Task completed in {iteration + 1} iterations")
        return result
    
    def _perceive(self, task: str) -> Dict[str, Any]:
        """Perceive the environment/task"""
        return {
            "task": task,
            "context": self.state.context,
            "tools_available": len(self.tools)
        }
    
    def _think(self, observation: Dict, goal: str) -> Dict[str, Any]:
        """Reasoning step"""
        # Base implementation - override for specific algorithms
        return {
            "observation": observation,
            "goal": goal,
            "plan": []
        }
    
    def _act(self, reasoning: Dict) -> Any:
        """Action step"""
        # Base implementation
        return reasoning
    
    def _update_state(self, observation: Dict, action: Any):
        """Update agent state"""
        self.state.history.append({
            "observation": observation,
            "action": action,
            "timestamp": asyncio.get_event_loop().time()
        })
        
        # Persist to memory backend if available
        if self.memory_backend:
            self._persist_memory()
    
    def _is_complete(self, task: str, action: Any) -> bool:
        """Check if task is complete"""
        # Override based on specific criteria
        return False
    
    def _serialize_state(self) -> Dict:
        """Serialize current state"""
        return {
            "memory": self.state.memory,
            "context": self.state.context,
            "history_length": len(self.state.history)
        }
    
    def _persist_memory(self):
        """Persist memory to backend"""
        if self.memory_backend:
            try:
                self.memory_backend.save(self.state.memory)
            except Exception as e:
                logger.error(f"Failed to persist memory: {e}")
    
    def reset(self):
        """Reset agent state"""
        self.state = AgentState()
        logger.info("Agent state reset")
    
    def get_history(self) -> List[Dict]:
        """Get execution history"""
        return self.state.history.copy()
