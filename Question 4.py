
import math

r_o = 100
r_i = 20
w_o = 1.5
w_i = 0
pi_o = 10
pi_i = 200
lambda_E = 1
lambda_I = 21/8 #not sure about this number
schedule = [0]*32

def time(stage):
    return 9+(0.25*(stage-1))


def lambda_It(stage):
    if stage in (1,2,3,4,29,30,31,32):
        return lambda_I
    else:
        a = (2*math.pi/3)*(21-lambda_I)
        return lambda_I + a* abs(math.sin(3*math.pi*(time(stage)-9)))


def p_I(stage):
    return math.e**(-lambda_It(stage)*time(stage))*lambda_It(stage)*time(stage)

def p_E(stage):
    return math.e**(-lambda_E*time(stage))*lambda_E*time(stage)



#schedule = (0,1,0,....)
#state:(n/s, o , i, e ) where all of these are just numbers

def ns(state):
    return state[0]
def o(state):
    return state[1]
def i(state):
    return state[2]
def e(state):
    return state[3]


def revenue(state,decision, stage):
    if stage == 33:
        return -o(state)*pi_o - i(state)*pi_i
    else:
        if decision == d_e:
            if ns(state) == 0: #nobody scheduled
                return -i(state)*w_i-o(state)*w_o
            if ns(state) == 1: #somebody scheduled
                return -i(state)*w_i-(0.84+o(state))*w_o
        if decision == d_i:
            if ns(state) == 0:
                return r_i - o(state)*w_o - (i(state)-1)*w_i
            if ns(state) == 1:
                return r_i - (o(state)+0.84)*w_o-(i(state)-1)*w_i
        if decision == d_os:
            return 0.84*r_o - o(state)*w_o - i(state)*w_i
        if decision == d_ow:
            if ns(state) == 0:
                return r_o - (o(state) - 1)*w_o -i(state)*w_i
            if ns(state) ==1:
                return r_o - (o(state)-1+0.84)*w_o - i(state)*w_i
        if decision == d_n:
            if ns(state) == 0:
                return -o(state)*w_o-i(state)*w_i
            if ns(state) == 1:
                return -(o(state)+0.84)*w_o-i(state)*w_i

def P_i(decision, stage, state, next_state):
    if decision == d_i:
        if i(next_state) == i(state)-1:
            return 1-p_I(stage)
        if i(next_state) == i(state):
            return p_I(stage)
        else:
            return "calculation of i incorrect"
    else:
        if i(next_state) == i(state)+1:
            return p_I(stage)
        if i(next_state) == i(state):
            return p_I(stage)
        else:
            return "calculation of i incorrect"

def P_e(decision, stage, state, next_state):
    if decision == d_e:    #that is e(state) = 1
        if e(next_state) == e(state):   #is 1
            return p_E(stage)
        if e(next_state) != e(state):   #is 0
            return 1-p_E(stage)
    else:
        if e(next_state) == 1:
            return p_E(stage)
        if e(next_state) == 0:
            return 1-p_E(stage)

def P_ns(decision, stage, state, next_state):
    if ns(next_state) == schedule[stage]:   #this is the next stage because of my stupid numbering
        return 1
    if ns(next_state) != schedule[stage]:
        return 0

def P_o(decision, stage, state, next_state):
    if decision == d_ow:
        if ns(state) == 0:
            if o(next_state) == o(state)-1:
                return 1
            else:
                return 0
        if ns(state) == 1:
            if o(next_state) == o(state):
                return 0.84
            if o(next_state) == o(state)-1:
                return 0.16
    if decision == d_os:
        if o(next_state) == o(state):
            return 1
        else:
            return 0
    else:
        if ns(state) == 1:
            if o(next_state) == o(state) +1:
                return 0.84
            if o(next_state) == o(state):
                return 0.16
            else:
                return 0
        if ns(state) == 0:
            if o(next_state) == o(state):
                return 1
            else:
                return 0


