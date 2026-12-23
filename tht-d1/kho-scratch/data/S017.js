makeLesson("S017", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "go",
        -80,
        20
      ],
      [
        "say",
        "Sân chơi sẵn"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "set",
            "Đà",
            [
              "math",
              "abs",
              [
                "-",
                100,
                -80
              ]
            ]
          ],
          [
            "set",
            "Quãng",
            [
              "var",
              "Đà"
            ]
          ],
          [
            "if",
            [
              ">",
              [
                "var",
                "Quãng"
              ],
              150
            ],
            [
              [
                "set",
                "Quãng",
                150
              ]
            ]
          ],
          [
            "dx",
            [
              "var",
              "Quãng"
            ]
          ],
          [
            "either",
            [
              "<",
              [
                "pos"
              ],
              60
            ],
            [
              [
                "say",
                "Dừng non"
              ]
            ],
            [
              [
                "send",
                "Bắt"
              ]
            ]
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Bắt"
      ],
      [
        "wear",
        "Hai"
      ],
      [
        "say",
        "Bắt được"
      ]
    ],
    [
      1,
      [
        "receive",
        "Bắt"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Đà",
    "Quãng"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        1,
        2,
        2,
        3,
        2,
        0
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Quãng",
        40
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": 70,
    "startX": -80,
    "Đà": 180,
    "Quãng": 150,
    "say": "Bắt được"
  },
  "hint": "Hạ trần đà:Đổi 150 thành 40 rồi xem lời dừng non.",
  "positions": [
    [
      -80,
      20
    ],
    [
      30,
      -40
    ],
    [
      100,
      20
    ]
  ],
  "upright": true,
  "sizes": [
    80,
    36,
    36
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm bóng. Đà là khoảng từ chỗ xuất phát tới bạn đứng ở x 100, rồi cắt còn tối đa 150. Đủ xa thì bạn bắt, gần quá thì báo dừng non.",
    "call": "Bạn bắt hoặc báo bóng dừng non",
    "alt": 4
  }
});
