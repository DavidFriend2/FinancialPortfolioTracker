--
-- PostgreSQL database dump
--

\restrict iYwOw8aUbyBHa75WeMvZMac4klxnGTpANa50oKx0dHTSeOtH3EzejgUULFK4MPW

-- Dumped from database version 18.4 (Homebrew)
-- Dumped by pg_dump version 18.4 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: portfolio_tracker_schema; Type: SCHEMA; Schema: -; Owner: portfolio_tracker_db_user
--

CREATE SCHEMA portfolio_tracker_schema;


ALTER SCHEMA portfolio_tracker_schema OWNER TO portfolio_tracker_db_user;

--
-- Name: log_type; Type: TYPE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TYPE portfolio_tracker_schema.log_type AS ENUM (
    'LOGIN',
    'PAGE_VISIT',
    'SESSION_START'
);


ALTER TYPE portfolio_tracker_schema.log_type OWNER TO portfolio_tracker_db_user;

--
-- Name: portfolio_type; Type: TYPE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TYPE portfolio_tracker_schema.portfolio_type AS ENUM (
    'TAXABLE',
    'RETIREMENT',
    'EDUCATION',
    'OTHER'
);


ALTER TYPE portfolio_tracker_schema.portfolio_type OWNER TO portfolio_tracker_db_user;

--
-- Name: transaction_type; Type: TYPE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TYPE portfolio_tracker_schema.transaction_type AS ENUM (
    'BUY',
    'SELL'
);


ALTER TYPE portfolio_tracker_schema.transaction_type OWNER TO portfolio_tracker_db_user;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: financial_advisor; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.financial_advisor (
    user_id bigint NOT NULL,
    license_no bigint NOT NULL
);


ALTER TABLE portfolio_tracker_schema.financial_advisor OWNER TO portfolio_tracker_db_user;

--
-- Name: historical_stock_price; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.historical_stock_price (
    stock_price_id bigint NOT NULL,
    date_time timestamp without time zone DEFAULT now() NOT NULL,
    price numeric(12,2) NOT NULL,
    ticker_symbol character varying(5) NOT NULL,
    CONSTRAINT historical_stock_price_price_check CHECK ((price > (0)::numeric))
);


ALTER TABLE portfolio_tracker_schema.historical_stock_price OWNER TO portfolio_tracker_db_user;

--
-- Name: historical_stock_price_stock_price_id_seq; Type: SEQUENCE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE SEQUENCE portfolio_tracker_schema.historical_stock_price_stock_price_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE portfolio_tracker_schema.historical_stock_price_stock_price_id_seq OWNER TO portfolio_tracker_db_user;

--
-- Name: historical_stock_price_stock_price_id_seq; Type: SEQUENCE OWNED BY; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER SEQUENCE portfolio_tracker_schema.historical_stock_price_stock_price_id_seq OWNED BY portfolio_tracker_schema.historical_stock_price.stock_price_id;


--
-- Name: investor; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.investor (
    user_id bigint NOT NULL,
    advisor_id bigint
);


ALTER TABLE portfolio_tracker_schema.investor OWNER TO portfolio_tracker_db_user;

--
-- Name: portfolio; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.portfolio (
    portfolio_id bigint NOT NULL,
    name character varying(250) NOT NULL,
    cash_balance numeric(12,2) DEFAULT 0 NOT NULL,
    type portfolio_tracker_schema.portfolio_type DEFAULT 'TAXABLE'::portfolio_tracker_schema.portfolio_type NOT NULL,
    owner_id bigint NOT NULL,
    CONSTRAINT portfolio_cash_balance_check CHECK ((cash_balance >= (0)::numeric))
);


ALTER TABLE portfolio_tracker_schema.portfolio OWNER TO portfolio_tracker_db_user;

--
-- Name: portfolio_portfolio_id_seq; Type: SEQUENCE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE SEQUENCE portfolio_tracker_schema.portfolio_portfolio_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE portfolio_tracker_schema.portfolio_portfolio_id_seq OWNER TO portfolio_tracker_db_user;

--
-- Name: portfolio_portfolio_id_seq; Type: SEQUENCE OWNED BY; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER SEQUENCE portfolio_tracker_schema.portfolio_portfolio_id_seq OWNED BY portfolio_tracker_schema.portfolio.portfolio_id;


--
-- Name: site_usage_log; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.site_usage_log (
    log_id bigint NOT NULL,
    date_time timestamp without time zone DEFAULT now() NOT NULL,
    log_type portfolio_tracker_schema.log_type NOT NULL,
    user_id bigint NOT NULL
);


ALTER TABLE portfolio_tracker_schema.site_usage_log OWNER TO portfolio_tracker_db_user;

--
-- Name: site_usage_log_log_id_seq; Type: SEQUENCE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE SEQUENCE portfolio_tracker_schema.site_usage_log_log_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE portfolio_tracker_schema.site_usage_log_log_id_seq OWNER TO portfolio_tracker_db_user;

--
-- Name: site_usage_log_log_id_seq; Type: SEQUENCE OWNED BY; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER SEQUENCE portfolio_tracker_schema.site_usage_log_log_id_seq OWNED BY portfolio_tracker_schema.site_usage_log.log_id;


--
-- Name: stock; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.stock (
    ticker_symbol character varying(5) NOT NULL,
    company_name character varying(250) NOT NULL,
    exchange character varying(250) NOT NULL,
    updated_by_id bigint NOT NULL,
    CONSTRAINT stock_ticker_symbol_check CHECK (((ticker_symbol)::text ~ '^[A-Z]{1,5}$'::text))
);


ALTER TABLE portfolio_tracker_schema.stock OWNER TO portfolio_tracker_db_user;

--
-- Name: transaction; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.transaction (
    transaction_id bigint NOT NULL,
    cost numeric(12,2) NOT NULL,
    shares_qty bigint NOT NULL,
    date_time timestamp without time zone DEFAULT now() NOT NULL,
    type portfolio_tracker_schema.transaction_type,
    portfolio_id bigint NOT NULL,
    ticker_symbol character varying(5) NOT NULL,
    CONSTRAINT transaction_cost_check CHECK ((cost > (0)::numeric)),
    CONSTRAINT transaction_shares_qty_check CHECK ((shares_qty > 0))
);


ALTER TABLE portfolio_tracker_schema.transaction OWNER TO portfolio_tracker_db_user;

--
-- Name: transaction_transaction_id_seq; Type: SEQUENCE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE SEQUENCE portfolio_tracker_schema.transaction_transaction_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE portfolio_tracker_schema.transaction_transaction_id_seq OWNER TO portfolio_tracker_db_user;

--
-- Name: transaction_transaction_id_seq; Type: SEQUENCE OWNED BY; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER SEQUENCE portfolio_tracker_schema.transaction_transaction_id_seq OWNED BY portfolio_tracker_schema.transaction.transaction_id;


--
-- Name: user; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema."user" (
    user_id bigint NOT NULL,
    username character varying(50) NOT NULL,
    email character varying(255) NOT NULL,
    password_hash text NOT NULL,
    is_admin boolean DEFAULT false NOT NULL,
    CONSTRAINT user_email_check CHECK (((email)::text ~ '^[^@]+@[^@]+\.[^@]+$'::text)),
    CONSTRAINT user_username_check CHECK ((((username)::text ~ '^[A-Za-z0-9_-]+$'::text) AND ((username)::text ~ '[A-Za-z0-9]'::text)))
);


ALTER TABLE portfolio_tracker_schema."user" OWNER TO portfolio_tracker_db_user;

--
-- Name: user_user_id_seq; Type: SEQUENCE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE SEQUENCE portfolio_tracker_schema.user_user_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE portfolio_tracker_schema.user_user_id_seq OWNER TO portfolio_tracker_db_user;

--
-- Name: user_user_id_seq; Type: SEQUENCE OWNED BY; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER SEQUENCE portfolio_tracker_schema.user_user_id_seq OWNED BY portfolio_tracker_schema."user".user_id;


--
-- Name: watch_list; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.watch_list (
    list_id bigint NOT NULL,
    owner_id bigint NOT NULL,
    name character varying(250) NOT NULL,
    date_added date DEFAULT now() NOT NULL
);


ALTER TABLE portfolio_tracker_schema.watch_list OWNER TO portfolio_tracker_db_user;

--
-- Name: watch_list_list_id_seq; Type: SEQUENCE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE SEQUENCE portfolio_tracker_schema.watch_list_list_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE portfolio_tracker_schema.watch_list_list_id_seq OWNER TO portfolio_tracker_db_user;

--
-- Name: watch_list_list_id_seq; Type: SEQUENCE OWNED BY; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER SEQUENCE portfolio_tracker_schema.watch_list_list_id_seq OWNED BY portfolio_tracker_schema.watch_list.list_id;


--
-- Name: watches; Type: TABLE; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

CREATE TABLE portfolio_tracker_schema.watches (
    watch_list_id bigint NOT NULL,
    ticker_symbol character varying(5) NOT NULL
);


ALTER TABLE portfolio_tracker_schema.watches OWNER TO portfolio_tracker_db_user;

--
-- Name: historical_stock_price stock_price_id; Type: DEFAULT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.historical_stock_price ALTER COLUMN stock_price_id SET DEFAULT nextval('portfolio_tracker_schema.historical_stock_price_stock_price_id_seq'::regclass);


--
-- Name: portfolio portfolio_id; Type: DEFAULT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.portfolio ALTER COLUMN portfolio_id SET DEFAULT nextval('portfolio_tracker_schema.portfolio_portfolio_id_seq'::regclass);


--
-- Name: site_usage_log log_id; Type: DEFAULT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.site_usage_log ALTER COLUMN log_id SET DEFAULT nextval('portfolio_tracker_schema.site_usage_log_log_id_seq'::regclass);


--
-- Name: transaction transaction_id; Type: DEFAULT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.transaction ALTER COLUMN transaction_id SET DEFAULT nextval('portfolio_tracker_schema.transaction_transaction_id_seq'::regclass);


--
-- Name: user user_id; Type: DEFAULT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema."user" ALTER COLUMN user_id SET DEFAULT nextval('portfolio_tracker_schema.user_user_id_seq'::regclass);


--
-- Name: watch_list list_id; Type: DEFAULT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.watch_list ALTER COLUMN list_id SET DEFAULT nextval('portfolio_tracker_schema.watch_list_list_id_seq'::regclass);


--
-- Name: financial_advisor financial_advisor_license_no_key; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.financial_advisor
    ADD CONSTRAINT financial_advisor_license_no_key UNIQUE (license_no);


--
-- Name: financial_advisor financial_advisor_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.financial_advisor
    ADD CONSTRAINT financial_advisor_pkey PRIMARY KEY (user_id);


--
-- Name: historical_stock_price historical_stock_price_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.historical_stock_price
    ADD CONSTRAINT historical_stock_price_pkey PRIMARY KEY (stock_price_id);


--
-- Name: investor investor_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.investor
    ADD CONSTRAINT investor_pkey PRIMARY KEY (user_id);


--
-- Name: portfolio portfolio_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.portfolio
    ADD CONSTRAINT portfolio_pkey PRIMARY KEY (portfolio_id);


--
-- Name: site_usage_log site_usage_log_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.site_usage_log
    ADD CONSTRAINT site_usage_log_pkey PRIMARY KEY (log_id);


--
-- Name: stock stock_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.stock
    ADD CONSTRAINT stock_pkey PRIMARY KEY (ticker_symbol);


--
-- Name: transaction transaction_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.transaction
    ADD CONSTRAINT transaction_pkey PRIMARY KEY (transaction_id);


--
-- Name: user user_email_key; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema."user"
    ADD CONSTRAINT user_email_key UNIQUE (email);


--
-- Name: user user_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema."user"
    ADD CONSTRAINT user_pkey PRIMARY KEY (user_id);


--
-- Name: user user_username_key; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema."user"
    ADD CONSTRAINT user_username_key UNIQUE (username);


--
-- Name: watch_list watch_list_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.watch_list
    ADD CONSTRAINT watch_list_pkey PRIMARY KEY (list_id);


--
-- Name: watches watches_pkey; Type: CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.watches
    ADD CONSTRAINT watches_pkey PRIMARY KEY (watch_list_id, ticker_symbol);


--
-- Name: stock fk_admin; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.stock
    ADD CONSTRAINT fk_admin FOREIGN KEY (updated_by_id) REFERENCES portfolio_tracker_schema."user"(user_id);


--
-- Name: investor fk_advisor; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.investor
    ADD CONSTRAINT fk_advisor FOREIGN KEY (advisor_id) REFERENCES portfolio_tracker_schema.financial_advisor(user_id) ON DELETE SET NULL;


--
-- Name: portfolio fk_investor; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.portfolio
    ADD CONSTRAINT fk_investor FOREIGN KEY (owner_id) REFERENCES portfolio_tracker_schema.investor(user_id) ON DELETE CASCADE;


--
-- Name: transaction fk_portfolio; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.transaction
    ADD CONSTRAINT fk_portfolio FOREIGN KEY (portfolio_id) REFERENCES portfolio_tracker_schema.portfolio(portfolio_id) ON DELETE CASCADE;


--
-- Name: historical_stock_price fk_stock; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.historical_stock_price
    ADD CONSTRAINT fk_stock FOREIGN KEY (ticker_symbol) REFERENCES portfolio_tracker_schema.stock(ticker_symbol) ON DELETE CASCADE;


--
-- Name: transaction fk_stock; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.transaction
    ADD CONSTRAINT fk_stock FOREIGN KEY (ticker_symbol) REFERENCES portfolio_tracker_schema.stock(ticker_symbol) ON DELETE CASCADE;


--
-- Name: watches fk_stock; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.watches
    ADD CONSTRAINT fk_stock FOREIGN KEY (ticker_symbol) REFERENCES portfolio_tracker_schema.stock(ticker_symbol) ON DELETE CASCADE;


--
-- Name: financial_advisor fk_user; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.financial_advisor
    ADD CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES portfolio_tracker_schema."user"(user_id) ON DELETE CASCADE;


--
-- Name: investor fk_user; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.investor
    ADD CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES portfolio_tracker_schema."user"(user_id) ON DELETE CASCADE;


--
-- Name: site_usage_log fk_user; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.site_usage_log
    ADD CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES portfolio_tracker_schema."user"(user_id) ON DELETE CASCADE;


--
-- Name: watch_list fk_user; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.watch_list
    ADD CONSTRAINT fk_user FOREIGN KEY (owner_id) REFERENCES portfolio_tracker_schema."user"(user_id) ON DELETE CASCADE;


--
-- Name: watches fk_watch_list; Type: FK CONSTRAINT; Schema: portfolio_tracker_schema; Owner: portfolio_tracker_db_user
--

ALTER TABLE ONLY portfolio_tracker_schema.watches
    ADD CONSTRAINT fk_watch_list FOREIGN KEY (watch_list_id) REFERENCES portfolio_tracker_schema.watch_list(list_id) ON DELETE CASCADE;


--
-- PostgreSQL database dump complete
--

\unrestrict iYwOw8aUbyBHa75WeMvZMac4klxnGTpANa50oKx0dHTSeOtH3EzejgUULFK4MPW

