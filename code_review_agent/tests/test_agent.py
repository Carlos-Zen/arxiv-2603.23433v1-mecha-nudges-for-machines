"""
Tests for code_review_agent
"""

import pytest
import asyncio
from unittest.mock import Mock, patch

from code_review_agent import Agent
from code_review_agent import BaseAgent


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

class TestBaseAgent:
    """Test BaseAgent algorithm"""
    
    def test_initialization(self):
        """Test algorithm initialization"""
        algo = BaseAgent()
        assert algo is not None
    
    def test_run(self):
        """Test algorithm execution"""
        algo = BaseAgent()
        result = algo.run(
            observation="test_observation", goal="test_goal", memory="test_memory"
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
