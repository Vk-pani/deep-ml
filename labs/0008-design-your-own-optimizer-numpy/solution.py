# --- cell 1 ---
import numpy as np

def optimizer_step(param, grad, state, lr):
    '''
    Update a parameter using its gradient.
    
    Args:
        param: numpy array - current parameter values (any shape)
        grad: numpy array - gradient of loss w.r.t. param (same shape)
        state: dict - persists between calls, use to store any needed values
                      Example: state = {'step': 5, 'momentum': np.array([...])}
                      First call: state = {} (empty dict)
        lr: float - learning rate
    
    Returns:
        new_param: numpy array - updated parameter (must be same shape as param)
        state: dict - updated state dictionary
    '''
    # TODO: Implement your optimizer update rule
    # Hint: Think about gradient descent and how to use the gradient to update the parameter
    if state == {}:
        state = {'step':1, 'm': np.zeros_like(param), 'v': np.zeros_like(param)}
    else:
        state['step'] += 1
    beta_1 = 0.9
    beta_2 = 0.999
    epsilon = 1e-8
    
    state['m'] = beta_1 * state['m'] + (1-beta_1)*grad
    state['v'] = beta_2 * state['v'] + (1-beta_2) * np.square(grad)
    
    m_cap = state['m']/(1-beta_1**state['step'])
    v_cap = state['v']/(1-beta_2**state['step'])
     
    new_param = param - (lr/(np.sqrt(v_cap)+epsilon))*m_cap  # Replace with your update rule
    
    return new_param, state