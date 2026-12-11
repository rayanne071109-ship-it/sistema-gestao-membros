-- Consultas do dashboard do Sistema de Gestão de Membros

-- Total de membros
SELECT COUNT(*) AS total_membros
FROM membros;

-- Membros por perfil
SELECT perfil, COUNT(*) AS total
FROM membros
GROUP BY perfil
ORDER BY perfil;

-- Membros por cidade
SELECT cidade, COUNT(*) AS total
FROM membros
GROUP BY cidade
ORDER BY cidade;

-- Todos os membros, ordenados por nome
SELECT nome, email, cidade, endereco, perfil, data_cadastro
FROM membros
ORDER BY nome;
