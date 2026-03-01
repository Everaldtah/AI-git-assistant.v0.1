"""Tests for GitSmart"""

import pytest
from unittest.mock import patch, MagicMock
from gitsmart.git_utils import GitUtils
from gitsmart.commit_generator import CommitGenerator


class TestGitUtils:
    """Test git utilities"""
    
    @patch('subprocess.run')
    def test_is_git_repo_true(self, mock_run):
        """Test detecting git repository"""
        mock_run.return_value = MagicMock(returncode=0)
        assert GitUtils.is_git_repo() == True
    
    @patch('subprocess.run')
    def test_is_git_repo_false(self, mock_run):
        """Test detecting non-git directory"""
        mock_run.side_effect = Exception("Not a git repo")
        assert GitUtils.is_git_repo() == False
    
    @patch('subprocess.run')
    def test_get_staged_files(self, mock_run):
        """Test getting staged files"""
        mock_run.return_value = MagicMock(
            stdout="file1.py\nfile2.py\n",
            returncode=0
        )
        files = GitUtils.get_staged_files()
        assert len(files) == 2
        assert "file1.py" in files


class TestCommitGenerator:
    """Test commit message generation"""
    
    @patch('gitsmart.commit_generator.get_provider')
    @patch('gitsmart.commit_generator.git_utils')
    def test_generate_commit_message(self, mock_git, mock_provider):
        """Test commit message generation"""
        mock_git.get_staged_diff.return_value = "diff content"
        mock_git.get_staged_files.return_value = ["test.py"]
        
        mock_ai = MagicMock()
        mock_ai.generate_text.return_value = "feat: add new feature"
        mock_provider.return_value = mock_ai
        
        generator = CommitGenerator(mock_ai)
        message = generator.generate_commit_message()
        
        assert "feat:" in message


class TestConfig:
    """Test configuration management"""
    
    def test_default_config(self):
        """Test default configuration values"""
        from gitsmart.config import Config
        config = Config()
        
        assert config.get("provider") == "openai"
        assert config.get("language") == "english"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
