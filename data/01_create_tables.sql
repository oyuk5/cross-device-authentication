-- users table
CREATE TABLE users (
    id                     SERIAL      PRIMARY KEY,
    username               VARCHAR(50) UNIQUE NOT NULL,
    password_hash          VARCHAR(255) NOT NULL,
    mfa_enabled            BOOLEAN     NOT NULL DEFAULT FALSE,
    account_status         VARCHAR(20) NOT NULL DEFAULT 'active'
                                       CHECK (account_status IN ('active', 'locked', 'pending')),
    failed_login_attempts  SMALLINT    NOT NULL DEFAULT 0,
    lockout_until          TIMESTAMP,
    created_at             TIMESTAMP   NOT NULL DEFAULT NOW()
);

-- mouse_movements table
CREATE TABLE mouse_movements (
    id SERIAL PRIMARY KEY,
    session_id VARCHAR(20) NOT NULL,
    x FLOAT NOT NULL,
    y FLOAT NOT NULL,
    timestamp TIMESTAMP NOT NULL
    -- optionally: FOREIGN KEY (session_id) REFERENCES behavioral_sessions(id)
);

-- behavioral_sessions table (only for sessions?)
CREATE TABLE behavioral_sessions (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),ls
    session_start TIMESTAMP NOT NULL,
    session_end TIMESTAMP
);

-- keystrokes table, not yet clear
CREATE TABLE keystrokes (
    id SERIAL PRIMARY KEY,
    session_id VARCHAR(20) NOT NULL, -- could add FOREIGN KEY to behavioral_sessions
    key VARCHAR(20) NOT NULL,
    press_time TIMESTAMP NOT NULL,
    release_time TIMESTAMP NOT NULL,
    duration FLOAT GENERATED ALWAYS AS (EXTRACT(EPOCH FROM release_time - press_time)) STORED
);

-- login_context table
CREATE TABLE login_context (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_agent VARCHAR(512) NOT NULL,
    device_type VARCHAR(16) NOT NULL,
    os_name VARCHAR(64) NOT NULL,
    browser_name VARCHAR(64) NOT NULL,
    login_timestamp_utc DATETIME NOT NULL,
    timezone VARCHAR(64) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- dataset table test
CREATE TABLE keystroke_features (
    id SERIAL PRIMARY KEY,
    subject VARCHAR(10),
    session_index INT,
    rep INT,
    H_period FLOAT,
    DD_period_t FLOAT,
    UD_period_t FLOAT,
    H_t FLOAT,
    DD_t_i FLOAT,
    UD_t_i FLOAT,
    H_i FLOAT,
    DD_i_e FLOAT,
    UD_i_e FLOAT,
    H_e FLOAT,
    DD_e_five FLOAT,
    UD_e_five FLOAT,
    H_five FLOAT,
    DD_five_Shift_r FLOAT,
    UD_five_Shift_r FLOAT,
    H_Shift_r FLOAT,
    DD_Shift_r_o FLOAT,
    UD_Shift_r_o FLOAT,
    H_o FLOAT,
    DD_o_a FLOAT,
    UD_o_a FLOAT,
    H_a FLOAT,
    DD_a_n FLOAT,
    UD_a_n FLOAT,
    H_n FLOAT,
    DD_n_l FLOAT,
    UD_n_l FLOAT,
    H_l FLOAT,
    DD_l_Return FLOAT,
    UD_l_Return FLOAT,
    H_Return FLOAT
);

-- auth_sessions table
CREATE TABLE auth_sessions (
    id              SERIAL       PRIMARY KEY,
    user_id         INT          NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash      VARCHAR(255) UNIQUE NOT NULL,
    is_mfa_verified BOOLEAN      NOT NULL DEFAULT FALSE,
    expires_at      TIMESTAMP    NOT NULL,
    revoked         BOOLEAN      NOT NULL DEFAULT FALSE,
    created_at      TIMESTAMP    NOT NULL DEFAULT NOW()
);

-- mfa_factors table
CREATE TABLE mfa_factors (
    id         SERIAL    PRIMARY KEY,
    user_id    INT       NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    secret     TEXT      NOT NULL,
    verified   BOOLEAN   NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);


-- products table
CREATE TABLE products (
    id          SERIAL         PRIMARY KEY,
    name        VARCHAR(255)   NOT NULL,
    category    VARCHAR(100)   NOT NULL,
    price       NUMERIC(10, 2) NOT NULL,
    description TEXT,
    created_at  TIMESTAMP      NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_keystroke_subject ON keystroke_features(subject);
CREATE INDEX idx_keystroke_session ON keystroke_features(session_index);
