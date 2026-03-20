import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import MultimodalInput from './MultimodalInput';

// Mock matchMedia for Ant Design
window.matchMedia = window.matchMedia || function() {
    return {
        matches: false,
        addListener: function() {},
        removeListener: function() {}
    };
};

// Mock ResizeObserver for Ant Design
window.ResizeObserver = class ResizeObserver {
  observe() {}
  unobserve() {}
  disconnect() {}
};

describe('MultimodalInput RTL', () => {
  it('renders standard ARIA labels required for WCAG AAA', () => {
    render(<MultimodalInput onHarmonized={() => {}} />);
    expect(screen.getByLabelText(/Upload Photo Button/i)).toBeDefined();
    expect(screen.getByLabelText(/Record Voice Memo Button/i)).toBeDefined();
    expect(screen.getByLabelText(/Manual Medical Data Text Input Box/i)).toBeDefined();
  });

  it('triggers an accessible loading state when text is submitted', async () => {
    const mockOnHarmonized = vi.fn();
    render(<MultimodalInput onHarmonized={mockOnHarmonized} />);
    
    const input = screen.getByLabelText(/Manual Medical Data Text Input Box/i);
    fireEvent.change(input, { target: { value: 'Aspirin daily' } });
    
    const submitBtn = screen.getByLabelText(/Submit Text Analysis Request/i);
    fireEvent.click(submitBtn);
    
    await waitFor(() => {
      const liveRegion = screen.getByText(/System is extracting entities using AI/i);
      expect(liveRegion).toBeDefined();
    });
  });
});
