import torch
from torch import nn
import torch.nn.functional as F
import pytorch_lightning as pl


def get_eca_kernel_size(channel, gamma=2, b=1):
    k = int(abs((torch.log2(torch.tensor(channel, dtype=torch.float32)) / gamma) + (b / gamma)))
    return k if k % 2 == 1 else k + 1

class ECALayer(nn.Module):
    def __init__(self, channel, gamma=2, b=1):
        super(ECALayer, self).__init__()
        k_size = get_eca_kernel_size(channel, gamma, b)
        self.avg_pool = nn.AdaptiveAvgPool1d(1)
        self.conv = nn.Conv1d(1, 1, kernel_size=k_size, padding=(k_size - 1) // 2, bias=False)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        y = self.avg_pool(x)
        y = y.transpose(1, 2)
        y = self.conv(y)
        y = y.transpose(1, 2)
        y = self.sigmoid(y)
        return x * y


class CNNBlock(nn.Module):
    def __init__(self, in_channels, out_channels, kernel_size, padding):
        super(CNNBlock, self).__init__()
        self.block = nn.Sequential(
            nn.Conv1d(in_channels, out_channels, kernel_size=kernel_size, padding=padding, bias=False, stride=2),
            nn.BatchNorm1d(out_channels),
            nn.ReLU()
        )

    def forward(self, x):
        return self.block(x)


class ResidualBlock(nn.Module):
    def __init__(self, in_channels, out_channels):
        super(ResidualBlock, self).__init__()
        self.conv1 = CNNBlock(in_channels, out_channels, kernel_size=3, padding=1)
        self.conv2 = nn.Sequential(
            nn.Conv1d(out_channels, out_channels, kernel_size=3, padding=1, bias=False),
            nn.BatchNorm1d(out_channels)
        )
        self.eca = ECALayer(out_channels)
        self.relu = nn.ReLU()

        if in_channels != out_channels:
            self.shortcut = nn.Sequential(
                nn.Conv1d(in_channels, out_channels, kernel_size=1, bias=False, stride=2),
                nn.BatchNorm1d(out_channels)
            )
        else:
            self.shortcut = nn.Identity()

    def forward(self, x):
        residual = self.shortcut(x)
        out = self.conv1(x)
        out = self.conv2(out)
        out = self.eca(out)
        out = self.relu(out + residual)
        return out


class ECAResNet(pl.LightningModule):
    def __init__(self, input_channels=1, learning_rate=5e-3):
        super().__init__()
        self.save_hyperparameters()
        self.lr = learning_rate

        self.initial_conv = nn.Sequential(
            CNNBlock(input_channels, 64, kernel_size=7, padding=3),
            nn.MaxPool1d(kernel_size=3, stride=1, padding=1)
        )

        self.res_block1 = ResidualBlock(64, 128)
        self.res_block2 = ResidualBlock(128, 256)
        self.res_block3 = ResidualBlock(256, 512)

        self.avg_pool = nn.AdaptiveAvgPool1d(1)
        
        self.fcn = nn.Linear(512, 1)

    def forward(self, x):
        x = x.permute(0, 2, 1)

        x = self.initial_conv(x)
        x = self.res_block1(x)
        x = self.res_block2(x)
        x = self.res_block3(x)
        x = self.avg_pool(x).squeeze(-1)
        x = self.fcn(x)
        return x

    def training_step(self, batch, batch_idx):
        x, y, _ = batch
        y_hat = self(x).squeeze(-1)
        loss = F.l1_loss(y_hat, y)
        self.log("train_loss", loss)
        return loss

    def validation_step(self, batch, batch_idx):
        x, y, _ = batch
        y_hat = self(x).squeeze(-1)
        loss = F.l1_loss(y_hat, y)
        self.log("val_loss", loss)

    def test_step(self, batch, batch_idx):
        x, y, _ = batch
        y_hat = self(x).squeeze(-1)
        loss = F.l1_loss(y_hat, y)
        self.log("test_loss", loss)

    def configure_optimizers(self):
        optimizer = torch.optim.Adam(self.parameters(), lr=self.lr)
        scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=30, gamma=0.1)
        return [optimizer], [scheduler]
