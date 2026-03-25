"""
Tests for spec_eyes_accelerating
"""

import pytest
import asyncio
from unittest.mock import Mock, patch

from spec_eyes_accelerating import Agent
from spec_eyes_accelerating import TaskPlanner
from spec_eyes_accelerating import ToolSelector
from spec_eyes_accelerating import ChainOfThoughtReasoner


# Fixtures
@pytest.fixture
def agent():
    """Create a basic agent instance"""
    return Agent()


@pytest.fixture
def mock_tools():
    """Create mock tools"""
    return [
        Mock(name="tool1"),
        Mock(name="tool2")
    ]


# Basic Tests
class TestAgent:
    """Test Agent class"""
    
    def test_agent_initialization(self):
        """Test agent can be initialized"""
        agent = Agent()
        assert agent is not None
        assert agent.config == {}
    
    def test_agent_with_config(self):
        """Test agent with configuration"""
        config = {{"key": "value"}}
        agent = Agent(config=config)
        assert agent.config == config
    
    @pytest.mark.asyncio
    async def test_agent_run(self, agent):
        """Test agent run method"""
        result = await agent.run("test task")
        assert "output" in result
        assert "iterations" in result
    
    def test_agent_reset(self, agent):
        """Test agent reset"""
        agent.reset()
        assert len(agent.state.history) == 0
    
    def test_get_history(self, agent):
        """Test getting history"""
        history = agent.get_history()
        assert isinstance(history, list)


# Algorithm Tests

class TestTaskPlanner:
    """Test TaskPlanner algorithm"""
    
    def test_initialization(self):
        """Test algorithm initialization"""
        algo = TaskPlanner()
        assert algo is not None
    
    def test_run(self):
        """Test algorithm execution"""
        algo = TaskPlanner()
        result = algo.run(
            goal="test_goal", available_tools="test_available_tools", context="test_context"
        )
        assert isinstance(result, dict)

class TestToolSelector:
    """Test ToolSelector algorithm"""
    
    def test_initialization(self):
        """Test algorithm initialization"""
        algo = ToolSelector()
        assert algo is not None
    
    def test_run(self):
        """Test algorithm execution"""
        algo = ToolSelector()
        result = algo.run(
            task="test_task", available_tools="test_available_tools", tool_descriptions="test_tool_descriptions"
        )
        assert isinstance(result, dict)

class TestChainOfThoughtReasoner:
    """Test ChainOfThoughtReasoner algorithm"""
    
    def test_initialization(self):
        """Test algorithm initialization"""
        algo = ChainOfThoughtReasoner()
        assert algo is not None
    
    def test_run(self):
        """Test algorithm execution"""
        algo = ChainOfThoughtReasoner()
        result = algo.run(
            question="test_question", context="test_context", reasoning_steps="test_reasoning_steps"
        )
        assert isinstance(result, dict)


# Integration Tests
class TestIntegration:
    """Integration tests"""
    
    @pytest.mark.asyncio
    async def test_end_to_end(self):
        """Test end-to-end workflow"""
        agent = Agent()
        result = await agent.run("complex task")
        assert result is not None
        assert "output" in result
    
    @pytest.mark.asyncio
    async def test_with_tools(self, mock_tools):
        """Test agent with tools"""
        agent = Agent(tools=mock_tools)
        result = await agent.run("task requiring tools")
        assert result is not None


# Performance Tests
class TestPerformance:
    """Performance tests"""
    
    @pytest.mark.asyncio
    async def test_large_input(self):
        """Test with large input"""
        agent = Agent()
        large_task = "task " * 1000
        result = await agent.run(large_task)
        assert result is not None
