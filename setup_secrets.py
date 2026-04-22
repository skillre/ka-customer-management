#!/usr/bin/env python3
"""配置 Hugging Face Space Secrets"""

from huggingface_hub import HfApi

api = HfApi()

secrets = {
    'SUPABASE_URL': 'https://rciiphwxaxhubnkkahmj.supabase.co',
    'SUPABASE_KEY': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJjaWlwaHd4YXhodWJua2thaG1qIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzY4MjQxMTIsImV4cCI6MjA5MjQwMDExMn0.6N-cQE7yFqbNXOKAt_bKl-vh8mYFGpFFB4RU5cuoclc',
    'SUPABASE_SERVICE_KEY': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJjaWlwaHd4YXhodWJua2thaG1qIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc3NjgyNDExMiwiZXhwIjoyMDkyNDAwMTEyfQ.mUNoaTusvPVnQdLRJZnWTVGWFHO53DLLrNrYUcptOvY',
    'OPENAI_BASE_URL': 'https://integrate.api.nvidia.com/v1',
    'OPENAI_API_KEY': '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',
    'OPENAI_MODEL': 'z-ai/glm-5.1',
    'APP_SECRET_KEY': 'abc123def456ghi789jkl012mno345pqr',
}

for name, value in secrets.items():
    try:
        api.add_space_secret('skillre/agent_customer', name, value)
        print(f'✓ {name} 已添加')
    except Exception as e:
        print(f'✗ {name} 失败: {e}')

print('\n配置完成！')